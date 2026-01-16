from rest_framework import serializers
from .models import User
class Userserializer(serializers.ModelSerializer):
    class Meta:
        model=User
        field=['username','email','password','Profile_image']