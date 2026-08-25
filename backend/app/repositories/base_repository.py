from typing import Generic, TypeVar

from sqlalchemy.orm import Session


ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):

    model = None

    def __init__(
        self,
        db: Session,
    ):

        self.db = db

    def query(self):

        return self.db.query(
            self.model
        )

    def get_by_id(
        self,
        object_id: int,
    ):

        return (
            self.query()
            .filter(
                self.model.id == object_id
            )
            .first()
        )

    def get_all(self):

        return (
            self.query()
            .all()
        )

    def create(
        self,
        instance: ModelType,
    ):

        self.db.add(instance)

        self.db.commit()

        self.db.refresh(instance)

        return instance

    def delete(
        self,
        instance: ModelType,
    ):

        self.db.delete(instance)

        self.db.commit()