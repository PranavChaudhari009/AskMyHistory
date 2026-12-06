import pytest

from sqlalchemy.exc import IntegrityError
from database.models.browser_profiles import Browserprofile
from database.models.pages import Pages


# def test_duplicate_profile_path(db_session):

#     profile1 = Browserprofile(
#         profile_name="Personal",
#         profile_path="C:/Chrome/Default"
#     )

#     profile2 = Browserprofile(
#         profile_name="College",
#         profile_path="C:/Chrome/Default"
#     )

#     db_session.add(profile1)
#     db_session.commit()

#     db_session.add(profile2)

#     with pytest.raises(IntegrityError):
#         db_session.commit()

#     db_session.rollback()

# def test_browser_profile_defaults(db_session):

#     profile = Browserprofile(
#         profile_name="Personal",
#         profile_path="C:/Chrome/Default"
#     )

#     db_session.add(profile)
#     db_session.commit()
#     db_session.refresh(profile)

#     assert profile.browser_type == "chrome"
#     assert profile.is_connected is False
#     assert profile.created_at is not None
#     assert profile.updated_at is not None    


def test_duplicate_page_url(db_session):

    url1 = Pages(
        title="GitHub",
        url="https://github.com",
        domain="github.com"
    )

    url2 = Pages(
        title="GitHub",
        url="https://github.com",
        domain="github.com"
    )

    db_session.add(url1)
    db_session.commit()

    db_session.add(url2)

    with pytest.raises(IntegrityError, match="UNIQUE constraint failed"):
        db_session.commit()

    db_session.rollback()