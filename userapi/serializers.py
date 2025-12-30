from rest_framework import serializers
from userapi.models import*


class UserregistrationSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ['username','email','password']

    def create(self, validated_data):
        
        user = User.objects.create_user(
            username = validated_data['username'],
            email = validated_data['email'],
            password = validated_data['password']
        )

        return user
    
class ServiceSerializer(serializers.ModelSerializer):

    class Meta:

        model = ServiceRequestModel

        exclude =('user',)