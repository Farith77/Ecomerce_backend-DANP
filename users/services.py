from rest_framework.authtoken.models import Token
from .repositories import UserRepository


class UserService:
    def __init__(self, repository: UserRepository = None):
        self.repository = repository or UserRepository()

    def get_or_create_token(self, user) -> str:
        token, _ = Token.objects.get_or_create(user=user)
        return token.key

    def get_profile(self, user_id: int):
        return self.repository.get_by_id(user_id)
