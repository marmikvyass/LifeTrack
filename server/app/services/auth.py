from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.repositories.user_repo import UserRepository
from app.schema.auth import UserRegister, UserLogin
from app.core.security import verify_password, create_access_token


class UserAlreadyExist(Exception):
    pass

class InvalidCreds(Exception):
    pass

class InactiveUserError(Exception):
    pass

class AuthService:

    @staticmethod
    def register(db : Session, user_data : UserRegister):
        email = user_data.email
        username = user_data.username

        existing_email = UserRepository.get_by_email(db, email)
        if existing_email:
            raise UserAlreadyExist("User with this email is already registered")

        existing_username = UserRepository.get_by_username(db, username)
        if existing_username:
            raise UserAlreadyExist("User with this username is already registered")

        try:
            user = UserRepository.register(db, user_data)
            db.commit()
            db.refresh(user)
            return user

        except IntegrityError:
            db.rollback()
            raise UserAlreadyExist(
                "User with this username or email is already registered"
            )

    @staticmethod
    def login(db :Session, email : str, password: str):

        user = UserRepository.get_by_email(db, email)
        if not user:
            raise InvalidCreds(
                "User with this email does not exist"
            )

        verified_user = verify_password(password, user.password)
        if not verified_user:
            raise InvalidCreds(
                "Please enter valid credentials, Incorrect password"
            )

        access_token = create_access_token(user.id)

        return {
            'user' : user,
            'access_token' : access_token,
            'token_type' : 'bearer'
        }
