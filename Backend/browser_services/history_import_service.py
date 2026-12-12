
import sqlite3
import tempfile
import time

from pathlib import Path
from datetime import datetime, timedelta, timezone
from contextlib import closing

from sqlalchemy.orm import Session

from browser_services.visit_service import VisitService
from browser_services.profile_service import ProfileService
from browser_services.settings_service import SettingsService

from repositories.visit_repository import visit_repository


class HistoryImportService:

    CHROME_EPOCH = datetime(1601, 1, 1)

    def __init__(self, db: Session):

        self.db = db

        self.visit_service = VisitService(db)
        self.profile_service = ProfileService(db)
        self.settings_service = SettingsService(db)

        self.visit_repository = visit_repository


    def _chrome_time_to_datetime(self, chrome_time):

        return self.CHROME_EPOCH + timedelta(
            microseconds=chrome_time
        )


    def _datetime_to_chrome_time(self, value):

        delta = value - self.CHROME_EPOCH

        return (
            delta.days * 86400 * 1000000
            + delta.seconds * 1000000
            + delta.microseconds
        )


    def _read_chrome_history(self, history_path, days):

        cutoff_date = (
            datetime.now(timezone.utc)
            .replace(tzinfo=None)
            - timedelta(days=days)
        )

        cutoff_time = self._datetime_to_chrome_time(
            cutoff_date
        )

        query = """
            SELECT
                visits.id,
                urls.url,
                urls.title,
                visits.visit_time
            FROM visits
            JOIN urls ON visits.url = urls.id
            WHERE visits.visit_time >= ?
            ORDER BY visits.visit_time ASC
        """

        print("Creating temporary directory...", flush=True)

        with tempfile.TemporaryDirectory() as temp_dir:

            copy_path = Path(temp_dir) / "History_copy"

            source_uri = (
                history_path.resolve().as_uri()
                + "?mode=ro"
            )

            print("Opening Chrome History database...", flush=True)

            with closing(
                sqlite3.connect(
                    source_uri,
                    uri=True,
                    timeout=5
                )
            ) as source:

                print("Chrome database opened", flush=True)

                with closing(
                    sqlite3.connect(copy_path)
                ) as destination:

                    print(
                        "Starting Chrome database backup...",
                        flush=True
                    )

                    backup_start = time.monotonic()

                    def backup_progress(status, remaining, total):

                        if time.monotonic() - backup_start > 30:

                            raise TimeoutError(
                                "Chrome database backup timed out. "
                                "Close Chrome and try again."
                            )

                    source.backup(
                        destination,
                        pages=256,
                        progress=backup_progress,
                        sleep=0.1
                    )

                    print(
                        "Chrome database backup completed",
                        flush=True
                    )

                    print(
                        "Executing history query...",
                        flush=True
                    )

                    cursor = destination.execute(
                        query,
                        (cutoff_time,)
                    )

                    records = cursor.fetchall()

                    print(
                        f"Found {len(records)} history records",
                        flush=True
                    )

                    return records


    def import_history(self, profile_id: int):

        print("\nStarting history import...", flush=True)

        import_start = time.monotonic()

        # 1. Validate browser profile

        profile = self.profile_service.get_profile(
            profile_id
        )

        print(
            f"Browser profile: {profile.profile_name}",
            flush=True
        )

        # 2. Locate Chrome History database

        history_path = Path(profile.profile_path) / "History"

        print(f"History path: {history_path}", flush=True)

        if not history_path.is_file():

            raise FileNotFoundError(
                f"Chrome History not found: {history_path}"
            )

        print("History file exists", flush=True)

        # 3. Get import settings

        days = self.settings_service.get_setting(
            "history_import_days",
            180
        )

        if type(days) is not int or days <= 0:

            raise ValueError("Invalid history import days")

        print(f"Import days: {days}", flush=True)

        # 4. Read Chrome history

        print("Reading Chrome history...", flush=True)

        history = self._read_chrome_history(
            history_path,
            days
        )

        # 5. Initialize counters

        imported = 0
        skipped = 0

        total_records = len(history)

        print("Processing history records...", flush=True)

        # 6. Process each visit

        for index, record in enumerate(history, start=1):

            source_id, url, title, chrome_time = record

            try:

                if not url or not url.startswith(
                    ("http://", "https://")
                ):

                    skipped += 1

                elif self.visit_repository.get_by_source_visit_id(
                    self.db,
                    profile_id,
                    source_id
                ) is not None:

                    skipped += 1

                else:

                    visited_at = self._chrome_time_to_datetime(
                        chrome_time
                    )

                    self.visit_service.record_visit(
    profile_id=profile_id,
    url=url,
    title=title,
    visited_at=visited_at,
    source_visit_id=source_id,
    source="chrome_history"
)

                    imported += 1

            except Exception:

                self.db.rollback()

                print(
                    f"Failed to import source visit: {source_id}",
                    flush=True
                )

                raise

            if index % 100 == 0 or index == total_records:

                print(
                    f"Processed: {index}/{total_records} | "
                    f"Imported: {imported} | "
                    f"Skipped: {skipped}",
                    flush=True
                )

        # 7. Update synchronization timestamp

        print("Updating profile sync timestamp...", flush=True)

        self.profile_service.update_last_synced(
            profile_id
        )

        # 8. Calculate execution time

        elapsed = round(
            time.monotonic() - import_start,
            2
        )

        # 9. Return import summary

        result = {
            "profile_id": profile_id,
            "total_records": total_records,
            "imported": imported,
            "skipped": skipped,
            "execution_time_seconds": elapsed,
            "status": "completed"
        }

        print("\nHistory import completed!", flush=True)

        return result
