Day - 12
--------------

What is the Virtual Environment? 
it is like a seperate box for each project.
 
- Each project have its own Libraries.
- Avoids conflicts  
 
 
Flow:
1) Create a Folder
2) Create venv
3) Activate venv
4) Install Django
5) Create a Django project
6) Run server
 
Commands:
creating venv: python -m venv venv
activate venv: venv\Scripts\Activate
install django: pip install django 
creating project: django-admin startproject FirstPRJ .
run server: python manage.py runserver



Day - 13
--------------

1) created folder
2) created venv
3) activated venv
4) install django
5) created django project folder
6) run the server
7) makemigrations

python manage.py makemigrations

8) migrate
python manage.py migrate 

9) create super user
python manage.py createsuperuser

10) create app
python manage.py startapp <appname>

11) mention app name into setting.py(Installed apps)
 
makemigrations:
this creates migration files based on changes in models.py 
commands: python manage.py makemigrations

migrate:
it is used to apply those migration files to the database.
command: python manage.py migrate

manage.py : used to run server 
settings.py : Main configuration file
urls.py: Handles URL routing 
wsgi.py / asgi.py: Used for deployment 
models.py : Define database tables
Views.py : Business logics 
admin.py : Register models to admin panel 
apps.py : APP configuration 
tests.py : write the test cases 
migratoins/ : Stores migrations files

What is CRUD ?
CRUD means database operations.
 
C --> create
R --> Read
U --> Update
D --> Delete

Day - 14
--------------
AccountsAPP/models.py

from django.db import models
 
class Registration(models.Model):
    name  = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.TextField()
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    terms_and_conditions = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
   
    def __str__(self):
        return self.email



AccountsAPP/admin.py
from django.contrib import admin
from .models import Registration

admin.site.register(Registration)

What is serializers.py file and usage?

Day - 15
--------------

from rest_framework import serializers
from .models import Registration
 
class RegistrationSerrializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = '__all__'
 
 
 
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Registration
from .serializers import RegistrationSerrializer  
 
 
class RegistrationCreate(APIView):
    def post(self, request):
        Y = RegistrationSerrializer(data=request.data)
        if Y.is_valid():
            Y.save()
            return Response(Y.data, status=status.HTTP_201_CREATED)
        return Response(Y.errors, status=status.HTTP_400_BAD_REQUEST)
           
 
 
 
 Day - 16
 ----------
 urls.py (AccountsAPP)

 from django.urls import path
from .views import RegistrationCreate
 
 
urlpatterns = [
    path('Register/', RegistrationCreate.as_view()),
]

urls.py (Devon)

from django.contrib import admin
from django.urls import path, include
 
urlpatterns = [
    path('admin/', admin.site.urls),
    path('Accounts/', include('AccountsAPP.urls')),
]


Day - 18
----------
views.py

class RegistrationGET(APIView):
    def get(self, request):
        x = Registration.objects.all()
        y = RegistrationSerializer(x, many=True)
        return Response(y.data, status=status.HTTP_200_OK)

urls.py (AccountsAPP)

from django.urls import path
from .views import RegistrationCreate, RegistrationGET
 
 
urlpatterns = [
    path('Register/', RegistrationCreate.as_view()),
    path('RegisterGET/', RegistrationGET.as_view()),
]


Day - 19
----------
class RegistrationUpdate(APIView):
    def put(self, request, id):
        try:
            x = Registration.objects.get(id=id)
        except Registration.DoesNotExist:
            return Response(
                {"error": "Record NOT FOUND"},
                 status = status.HTTP_404_NOT_FOUND
            )
        y = RegistrationSerrializer(x, data=request.data)
        if y.is_valid():
            y.save()
            return Response(y.data, status=status.HTTP_200_OK)
        return Response(y.errors, status=status.HTTP_400_BAD_REQUEST)


urls
path('RegisterUPDATE/<int:id>/', RegistrationUpdate.as_view()),


Day - 20
---------
class RegistrationPatch(APIView):
    def patch(self, request, id):
        try:
            x = Registration.objects.get(id=id)
        except Registration.DoesNotExist:
            return Response(
                {"error": "Record NOT FOUND"},
                 status = status.HTTP_404_NOT_FOUND
            )
        y = RegistrationSerrializer(x, data=request.data, partial=True)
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

urls
    path('RegisterPatch/<int:id>/', RegistrationPatch.as_view()),
    path('RegisterDelete/<int:id>/', RegistrationDelete.as_view()),
 


 Day - 21
 --------       

requirements.txt file:
It will store packages with versions.
pip freeze > requirements.txt
 
 
**********************
.env :
 
It will store environment variables.
 
1) Secret keys 
2) Database credentials
3) API keys
 
pip install python-decouple
 
.gitignore :
 
files or folders to ingore.
 
To avoid uploading
1) Sesitive file (.env)
2) Cache files 
3) virtual environment


Day - 22
--------

git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Vikky1010/Django_Project_Devon.git
git push -u origin main
