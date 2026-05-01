from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework.authtoken.models import Token
from users.models import PasswordResetOTP
from users.models import User


# Registration
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password', 'password2')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError("Пароли не совпадают!")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        # Token.objects.create(user=user)  
        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(email=attrs['email'], password=attrs['password'])
        if not user:
            raise serializers.ValidationError("Неверные email или пароль!")

        token, _ = Token.objects.get_or_create(user=user)
        return {'token': token.key, 'email': user.email}

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'phone_number', 'date_joined', 'bio', 'avatar', 'address')
        read_only_fields = ('email',)

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only = True)
    new_password = serializers.CharField(
        write_only=True,
        validators=[validate_password] 
    )

    def validate(self,attrs):
        user = self.context['request'].user
        if not user.check_password(attrs['old_password']):
            raise serializers.ValidationError("Старый пароль неверный")
        return attrs

    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(
            self.validated_data['new_password']
        )
        return user

class RequestOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate(self, attrs):
        email = attrs['email']
        if not User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Пользователь с таким email не найден.")
        return attrs

class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=4)

    def validate(self, attrs):
        email = attrs['email']
        otp = attrs['otp']

        user = User.objects.filter(email=email).first()
        if not user:
            raise serializers.ValidationError({"email": "Пользователь не найден."})

        otp_obj = PasswordResetOTP.objects.filter(otp_code=otp).first()

        if not otp_obj:
            raise serializers.ValidationError({"otp": "Неверный код."})

        if otp_obj.is_expired():
            raise serializers.ValidationError({"otp": "Код истёк."})

        attrs['otp_obj'] = otp_obj
        attrs['user'] = user
        return attrs



class ResetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
    new_password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if attrs["new_password"] != attrs["confirm_password"]:
            raise serializers.ValidationError({
                "confirm_password": "Пароли не совпадают."
            })

        user = User.objects.filter(email=attrs["email"]).first()
        if not user:
            raise serializers.ValidationError({"email": "Пользователь не найден."})

        # Проверяем что OTP был верифицирован
        otp_obj = PasswordResetOTP.objects.filter(
            user=user,
            is_used=False,
            is_verified=True
        ).first()

        if not otp_obj:
            raise serializers.ValidationError({"otp": "Сначала подтвердите OTP."})

        if otp_obj.is_expired():
            raise serializers.ValidationError({"otp": "Код истёк."})

        attrs['otp_obj'] = otp_obj
        attrs['user'] = user
        return attrs