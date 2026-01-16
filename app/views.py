from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from serializers import Userserializer
from rest_framework.decorators import api_view
from django.core.mail import EmailMessage
# Create your views here.
from .models import *
import random

@api_view(['POST'])
def user_added(request):
    serializer=Userserializer(data=request.data)
    if serializer.is_valid():
        username=serializer.validated_data['username']
        email=serializer.validated_data['email']
        password=serializer.validated_data['password']
        # image=request.FILES['Profile_image']
        serializer.save()
        User.objects.create(
            username=username,
            email=email,
            password=password,
            # Profile_image=Profile_image
        )
        mail=EmailMessage(
            subject=f"hi {username} was sucefully signup",
            body=f"your password is {password}",
            from_email="kavyaachhe@gmail.com",
            to=[email]
        )
        mail.send()
        return Response(
            {"message":"user created"},status=status.HTTP_200_OK)
    return Response({"message":"invalid"},status=status.HTTP_400_BAD_REQUEST)
        
# from django.contrib.auth import authenticate

@api_view(['POST'])
def login(request):
        email=request.POST.get("email")
        password=request.POST.get("password")
        try:
            user=User.objects.get(email=email,password=password)
            return Response({"message":"login successful"})
        except:
            return Response({"error":"invalid credentials"})

@api_view(['POST'])
def otp(request):
    email=request.POST.get("email")
    try:
        user=User.objects.get(email=email)
        otp=str(random.randint(100000,999999))

        user.save()
        EmailMessage(
             subject="otp is",
             body=f"{otp} is yout otp",
             from_email="kavyaachhe@gmail.com",
             to=[email]
        ).send()
        return Response({"message":"otp sent"})
    except:
        return Response({"message":"email not found"})

def reser(request):
     email=request.POST.get("email")
     otp=request.POST.get("otp")
     new_password=request.data.get("password")