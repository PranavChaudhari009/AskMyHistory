from sqlalchemy.orm import Session

from repositories.category_repository import category_repository
from utils.category_rules import CATEGORY_RULES


class CategoryService:

    def __init__(self, db: Session):
        self.db = db
        self.category_repository = category_repository

    def classify_domain(self, domain: str) -> str:

        domain = domain.lower().strip().rstrip(".")

        for category, domains in CATEGORY_RULES.items():

            for known_domain in domains:

                if (
                    domain == known_domain
                    or domain.endswith("." + known_domain)
                ):
                    return category

        return "Uncategorized"

    def get_category_for_domain(self, domain: str):

        category_name = self.classify_domain(domain)

        category = self.category_repository.get_by_name(
            self.db,
            category_name
        )

        if category is None:
            raise ValueError(
                f"Category '{category_name}' not found in database"
            )

        return category