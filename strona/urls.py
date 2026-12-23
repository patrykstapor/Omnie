from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('o-mnie/', views.about, name='about'),
    path('projekty/', views.projects, name='projects'),
    path('kontakt/', views.contact, name='contact'),
]
