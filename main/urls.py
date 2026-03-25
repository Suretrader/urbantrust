from django.urls import path
from . import views

urlpatterns = [
    path('', views.Home, name="home" ),
    path('about/', views.About, name="about" ),
    path('contact/', views.Contact, name="contact" ),
    path('services/', views.Services, name="services" ),
    path('properties/', views.Properties, name="properties" ),
    path('index/', views.Index, name="index" ),
    path('property4/', views.Property4, name="about" ),
]