from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.Serializer):
    username = serializers.CharField(max_length = 128)
    email = serializers.EmailField()
    password = serializers.CharField(max_length = 128)

    class Meta:
        model = Student,
        fields = ["username","email","password"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        return Student.objects.create(**validated_data)
    

    




    
    

