from .models import User


class UserRepository:
    def get_by_id(self, user_id: int):
        return User.objects.filter(id=user_id).first()

    def get_by_username(self, username: str):
        return User.objects.filter(username=username).first()

    def create(self, validated_data: dict) -> User:
        return User.objects.create(**validated_data)
