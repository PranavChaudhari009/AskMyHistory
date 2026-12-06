import json

from database.models.categories import Categories
from database.models.setting import Setting
from database.connection import SessionLocal


DEFAULT_CATEGORIES = [
    {
        "name": "Education",
        "description": "Educational and learning websites",
        "color": "#22c55e",
        "productivity_type": "productive"
    },
    {
        "name": "Development",
        "description": "Programming and software development",
        "color": "#047cf3",
        "productivity_type": "productive"
    },
    {
        "name": "Social Media",
        "description": "Social networking and social media platforms",
        "color": "#ed5109",
        "productivity_type": "distracting"
    },
    {
        "name": "Entertainment",
        "description": "Movies, web series and entertainment",
        "color": "#b30def",
        "productivity_type": "distracting"
    },
    {
        "name": "News",
        "description": "News and information websites",
        "color": "#f0f413",
        "productivity_type": "neutral"
    },
    {
        "name": "Shopping",
        "description": "Online shopping and e-commerce websites",
        "color": "#0b17ed",
        "productivity_type": "neutral"
    },
    {
        "name": "AI Tools",
        "description": "Artificial intelligence tools and platforms",
        "color": "#024961",
        "productivity_type": "neutral"
    },
    {
        "name": "Gaming",
        "description": "Gaming and browser-based games",
        "color": "#f50a31",
        "productivity_type": "distracting"
    },
    {
        "name": "Finance",
        "description": "Finance and investment-related websites",
        "color": "#4f08ea",
        "productivity_type": "neutral"
    },
    {
        "name": "Communication",
        "description": "Messaging, email and video meetings",
        "color": "#161817",
        "productivity_type": "neutral"
    },
    {
        "name": "Work",
        "description": "Professional and work-related websites",
        "color": "#6366f1",
        "productivity_type": "productive"
    },
    {
        "name": "Uncategorized",
        "description": "Websites without an assigned category",
        "color": "#5b053f",
        "productivity_type": "neutral"
    }
]


DEFAULT_SETTINGS = {
    "theme": "dark",
    "onboarding_completed": False,
    "history_import_days": 180,
    "ai_provider": "gemini",
    "ai_model": None,
    "auto_sync_enabled": True,
    "wellbeing_enabled": True,
    "idle_timeout_seconds": 120,
    "start_on_boot": False,
    "timezone": None,
    "tracking_enabled": False,
    "setup_completed": False
}


def seed_categories(db):

    inserted_count = 0

    for category in DEFAULT_CATEGORIES:

        existing = db.query(Categories).filter(
            Categories.name == category["name"]
        ).first()

        if existing is None:

            new_category = Categories(**category)

            db.add(new_category)

            inserted_count += 1

    db.flush()

    return inserted_count


def seed_settings(db):

    inserted_count = 0

    for key, value in DEFAULT_SETTINGS.items():

        existing = db.query(Setting).filter(
            Setting.key == key
        ).first()

        if existing is None:

            new_setting = Setting(
                key=key,
                value=json.dumps(value)
            )

            db.add(new_setting)

            inserted_count += 1

    db.flush()

    return inserted_count


def seed_database():

    db = SessionLocal()

    try:

        category_count = seed_categories(db)
        settings_count = seed_settings(db)

        db.commit()

        print("Database seeded successfully.")
        print(f"New categories inserted: {category_count}")
        print(f"New settings inserted: {settings_count}")

    except Exception as e:

        db.rollback()

        print(f"Database seeding failed: {e}")

        raise

    finally:

        db.close()


if __name__ == "__main__":
    seed_database()

  