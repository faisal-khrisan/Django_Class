from rest_framework import serializers
from .models import Users 



class UserRegistrSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['id', 'username', 'email', 'password', 'role']

    def validate(self, data):
        if data['username'] == data['password']:
            raise serializers.ValidationError("Username and password cannot be the same.")
        return data

    def create(self, validated_data):

        user = Users.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role=validated_data['role']
        )
  
        return user

class UserSerializerWithId(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['id', 'username', 'email', 'role']


class UserSerializerNoId(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['username', 'email', 'role']