from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import User
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer
from .services import UserService


class RegisterView(generics.CreateAPIView):
    """POST /api/users/register/"""
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        service = UserService()
        token = service.get_or_create_token(user)

        return Response({
            "user": UserSerializer(user).data,
            "token": token,
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    """POST /api/users/login/"""
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']

        service = UserService()
        token = service.get_or_create_token(user)

        return Response({
            "user": UserSerializer(user).data,
            "token": token,
        })


class ProfileView(generics.RetrieveAPIView):
    """GET /api/users/profile/  (requiere Token)"""
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
