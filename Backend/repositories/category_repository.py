from .base_repository import BaseRepository, load_model


class CategoryRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("categories", "categories"))

    def get_by_name(self, db, name):
        return self.find_one(db, name=name)


category_repository = CategoryRepository()
