from sqlalchemy import select
from database.models.pages import Pages
from .base_repository import BaseRepository


class PageRepository(BaseRepository):
    def __init__(self):
        super().__init__(Pages)

    def get_by_url(self, db, url):
        return self.find_one(db, url=url)

    def get_by_title(self, db, title, skip=0, limit=100):
        return self.find(db, title=title, skip=skip, limit=limit)

    def get_by_domain(self, db, domain, skip=0, limit=100):
        return self.find(db, domain=domain, skip=skip, limit=limit)

    def get_by_category(self, db, category_id, skip=0, limit=100):
        return self.find(db, categories_id=category_id, skip=skip, limit=limit)

    def get_all(self, db, skip=0, limit=100):
        return self._list(db, select(Pages), skip, limit, (Pages.last_seen_at.desc(),))

    def search_by_title(self, db, keyword, skip=0, limit=100):
        stmt = select(Pages).where(Pages.title.icontains(keyword, autoescape=True))
        return self._list(db, stmt, skip, limit, (Pages.last_seen_at.desc(),))

    def search_by_url(self, db, keyword, skip=0, limit=100):
        stmt = select(Pages).where(Pages.url.icontains(keyword, autoescape=True))
        return self._list(db, stmt, skip, limit, (Pages.last_seen_at.desc(),))

    def update_title(self, db, page, title):
        return self.update(db, page, title=title)

    def update_category(self, db, page, category_id):
        return self.update(db, page, categories_id=category_id)

    def update_first_seen(self, db, page, visited_at):
        if visited_at < page.first_seen_at:
            return self.update(db, page, first_seen_at=visited_at)
        return page

    def update_last_seen(self, db, page, visited_at):
        if visited_at > page.last_seen_at:
            return self.update(db, page, last_seen_at=visited_at)
        return page

    def count_by_domain(self, db, domain):
        return self.count(db, domain=domain)


page_repository = PageRepository()
