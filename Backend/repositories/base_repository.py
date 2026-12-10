from importlib import import_module
from sqlalchemy import select, func, inspect
from sqlalchemy.orm import Session


def load_model(module_name, table_name):
    """Resolve the ORM class by table name, independent of singular/plural naming."""
    module = import_module(f"database.models.{module_name}")
    for obj in vars(module).values():
        if isinstance(obj, type) and getattr(obj, "__tablename__", None) == table_name:
            return obj
    raise ImportError(f"No mapped model for {table_name} in {module_name}")


class BaseRepository:
    def __init__(self, model):
        self.model = model

    def column(self, name):
        if name not in inspect(self.model).column_attrs.keys():
            raise ValueError(f"Unknown column {name!r} for {self.model.__name__}")
        return getattr(self.model, name)

    def _filtered(self, stmt, filters):
        for name, value in filters.items():
            stmt = stmt.where(self.column(name) == value)
        return stmt

    def _list(self, db, stmt, skip=0, limit=100, order_by=()):
        if skip < 0 or limit < 1:
            raise ValueError("skip must be >= 0 and limit must be >= 1")
        pk = inspect(self.model).primary_key
        stmt = stmt.order_by(*order_by, *[c.desc() for c in pk])
        return list(db.scalars(stmt.offset(skip).limit(limit)).all())

    def get_by_id(self, db: Session, record_id):
        return db.get(self.model, record_id)

    def get_all(self, db: Session, skip=0, limit=100):
        return self.find(db, skip=skip, limit=limit)

    def find(self, db: Session, *, skip=0, limit=100, **filters):
        return self._list(db, self._filtered(select(self.model), filters), skip, limit)

    def find_one(self, db: Session, **filters):
        return db.scalars(self._filtered(select(self.model), filters)).one_or_none()

    def exists(self, db: Session, **filters):
        stmt = self._filtered(select(self.model), filters)
        return bool(db.scalar(select(stmt.exists())))

    def create(self, db: Session, record):
        db.add(record)
        db.flush()
        return record

    def create_many(self, db: Session, records):
        records = list(records)
        db.add_all(records)
        db.flush()
        return records

    def update(self, db: Session, record, **changes):
        for name in changes:
            self.column(name)
            if any(inspect(self.model).get_property_by_column(c).key == name
                   for c in inspect(self.model).primary_key):
                raise ValueError("Cannot update primary key")
        for name, value in changes.items():
            setattr(record, name, value)
        db.flush()
        return record

    def count(self, db: Session, **filters):
        stmt = select(func.count()).select_from(self.model)
        return db.scalar(self._filtered(stmt, filters)) or 0
