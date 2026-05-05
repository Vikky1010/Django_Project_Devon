from AccountsAPP.serializers import RegistrationSerializer
from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *

class RegistrationView(APIView):
    def post(self, request):
        Y = RegistrationSerializer(data=request.data)
        if Y.is_valid():
            Y.save()
            return Response(Y.data, status=status.HTTP_201_CREATED)
        return Response(Y.errors, status=status.HTTP_400_BAD_REQUEST)

class RegistrationGET(APIView):
    def get(self, request):
        x = Registration.objects.all()
        y = RegistrationSerializer(x, many=True)
        return Response(y.data, status=status.HTTP_200_OK)
        
class RegistrationGETbyid(APIView):
    def get(self,request,id):
        try:
            x = Registration.objects.get(id=id)    
        except Registration.DoesNotExist:
            return Response(
                    {"Error": "Record Not Found"},
                    status=status.HTTP_404_NOT_FOUND
                )
        y = RegistrationSerializer(x)
        return Response(y.data, status=status.HTTP_200_OK)

class RegistrationGETbyemail(APIView):
    def get(self,request,email):
        try:
            x = Registration.objects.get(email = email)
        except Registration.DoesNotExist:
            return Response(
                {"Error" : "Record Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )
        y = RegistrationSerializer(x)
        return Response(y.data, status=status.HTTP_200_OK)

class RegistrationUpdate(APIView):
    def put(self, request, id):
        try:
            x = Registration.objects.get(id=id)
        except Registration.DoesNotExist:
            return Response(
                {"error": "Record NOT FOUND"},
                 status = status.HTTP_404_NOT_FOUND
            )
        y = RegistrationSerializer(x, data=request.data)
        if y.is_valid():
            y.save()
            return Response(y.data, status=status.HTTP_200_OK)
        return Response(y.errors, status=status.HTTP_400_BAD_REQUEST)
class RegistrationPatch(APIView):
    def patch(self, request, id):
        try:
            x = Registration.objects.get(id=id)
        except Registration.DoesNotExist:
            return Response(
                {"error": "Record NOT FOUND"},
                 status = status.HTTP_404_NOT_FOUND
            )
        y = RegistrationSerializer(x, data=request.data, partial=True)
        if y.is_valid():
            y.save()
            return Response(y.data, status=status.HTTP_200_OK)
        return Response(y.errors, status=status.HTTP_400_BAD_REQUEST)
 
 
class RegistrationDelete(APIView):
    def delete(self, request, id):
        try:
            x = Registration.objects.get(id=id)
        except Registration.DoesNotExist:
            return Response(
                {"error": "Record NOT FOUND"},
                 status = status.HTTP_404_NOT_FOUND
            )
        x.delete()
        return Response(
                {"message": "Record deleted successfully"},
                 status = status.HTTP_204_NO_CONTENT
            )






            