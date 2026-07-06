from django.contrib import admin
from django.urls import path
from.import views

urlpatterns = [
    path('register/', views.register, name="register"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout, name="logout"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('doctorsdetails/', views.docters, name="docters"),
    path('doctorslist/', views.doctorslist, name="docterslist"),
    path('doctorsedit/<int:id>', views.doctorsedit, name="doctorsedit"),
    path('doctorsdelete/<int:id>', views.doctorsdelete, name="doctersdelete"),
    path('doctorsfulldetails/<int:id>', views.doctorsfulldetails, name="doctorsfulldetails"),
    path('appointment/', views.appointment, name="appointment"),
    path('enqurries/', views.enqurries, name="enqurries"),
]
