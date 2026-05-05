from django.urls import path
from .views import *
 
 
urlpatterns = [
    path('Register/', RegistrationView.as_view()),
    path('RegisterGET/', RegistrationGET.as_view()),
    path('RegisterGETbyid/<int:id>/', RegistrationGETbyid.as_view()),
    path('RegisterGETbyemail/<str:email>/', RegistrationGETbyemail.as_view()),
    path('RegisterUPDATE/<int:id>/', RegistrationUpdate.as_view()),
    path('RegisterPATCH/<int:id>/', RegistrationPatch.as_view()),
    path('RegisterDELETE/<int:id>/', RegistrationDelete.as_view()),
]