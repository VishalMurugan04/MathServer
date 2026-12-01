from django.contrib import admin
from django.urls import path
from Mathapp import views

urlpatterns = [
    path('', views.churncalculator, name='churncalculator'),
]
