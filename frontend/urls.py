from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('contact/',views.contacts,name="contact"),
    path('',views.index,name="index"),
    path('blog-single/',views.blog_single,name="blog-single"),
    path('appoinment/',views.appoinment,name="appoinment"),
    path('doctors/',views.doctorss,name="doctors"),
    path('servieces/',views.servieces,name="servieces"),
    path('Appoinment/',views.Appoinment,name="Appoinment"),
]