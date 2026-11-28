from uuid import UUID

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.users import User
from app.schema.auth import UserRegister
from app.core.security import hash_password


class UserRepository:

    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        fetch_user_by_email = select(User).where(User.email == email)
        return db.scalar(fetch_user_by_email)
    @staticmethod
    def get_by_username(db: Session, username: str) -> User | None:
        fetch_user_by_username = select(User).where(User.username == username)
        return db.scalar(fetch_user_by_username)

    @staticmethod
    def get_by_id(db : Session, user_id: UUID) -> User | None:
        fetch_user_by_id = db.query(User).where(User.id == user_id)
        return db.scalar(fetch_user_by_id)
    @staticmethod
    def register(db: Session, user_data : UserRegister) -> User:
        user = User(
            email = str(user_data.email).lower(),
            username = user_data.username,
            password = hash_password(user_data.password)
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user
