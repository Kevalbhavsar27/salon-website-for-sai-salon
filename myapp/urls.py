from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('wedding/', views.wedding, name='wedding'),
    path('review/', views.review, name='review'),
    path('contact/', views.contact, name='contact'),
]