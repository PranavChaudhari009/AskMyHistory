from datetime import datetime

from database.connection import SessionLocal
from browser_services.activity_service import ActivityService

db = SessionLocal()

try:

    service = ActivityService(db)

    activity = service.record_activity(
        profile_id=1,
        page_id=1,
        started_at=datetime(2026, 12, 12, 10, 0),
        ended_at=datetime(2026, 12, 12, 10, 15)
    )

    if activity is not None:
        print("Activity ID:", activity.id)
        print("Duration:", activity.duration_seconds)
    else:
        print("Tracking is disabled")

finally:
    db.close()