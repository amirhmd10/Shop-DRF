from jwt.utils import force_bytes
from rest_framework import generics , permissions ,status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer,LoginSerializer,UserSerializer , PasswordReserConfirmSerializer, PasswordResetRequestSerializer
from django.utils.http import urlsafe_base64_encode
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.template.loader import  render_to_string
from django.conf import settings





User = get_user_model()

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all()

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self,request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.data)


class UserProfileView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class PasswordReserRequestView(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self,request):
        serializer = PasswordReserConfirmSerializer(data=request.data)

        if not serializer.is_valid():
            return Response({'detail':'if email  exist  will send '} , status=status.HTTP_200_OK)
        email = serializer.validated_data['email']
        try:
            user = User.objects.get(ewmail__iexact=email)
        except User.DoesNotExist:
            return Response({'detail':'user does not exist'} , status=status.HTTP_200_OK)

        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)

        frontend_url = f'http://127.0.0.1:8000/rest-password/?uid={uid}&token={token}'
        subject = 'Password Reset - DigiStor'
        message = f'hi {user.get_full_name() or user.email} \n \n for reset password click on blow link \n \n {frontend_url}'
        from_email = settings.DEFAULT_FROM_EMAIL
        recipient_list = [user.ewmail]
        send_mail(subject, message, from_email, recipient_list, fail_silently=False)

        return Response({'detail':'password reset link sent successfully'} , status=status.HTTP_200_OK)


class PasswordReserConfirmView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request):
        serializer = PasswordReserConfirmSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        serializer.save()
        return Response({'detail':'password reset link sent successfully'} , status=status.HTTP_200_OK)







