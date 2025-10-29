from datetime import datetime
from rest_framework import serializers
from django.contrib.auth.hashers import make_password, check_password
from .models import Admin


class AdminSerializer(serializers.ModelSerializer):
    username = serializers.CharField(max_length=10)
    email = serializers.EmailField()
    password = serializers.CharField(max_length=128)
    created_at = serializers.DateTimeField(default=datetime.now)

    class Meta:
        model = Admin
        fields = [
            "id",
            "username",
            "email",
            "password",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def create(self, validated_data):
        return Admin.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.username = validated_data.get("username", instance.username)
        instance.email = validated_data.get("email", instance.email)
        instance.password = make_password(
            validated_data.get("password", instance.password)
        )
        instance.save()
        return instance


class AdminLoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True, write_only=True)

    def validate(self, data):
        username = data.get("username")
        password = data.get("password")

        try:
            admin = Admin.objects.get(username=username)
        except Admin.DoesNotExist:
            raise serializers.ValidationError({"error": "Invalid username or password"})

        if not check_password(password, admin.password):
            raise serializers.ValidationError({"error": "Invalid username or password"})

        data["admin"] = admin
        return data
