from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('addDepartment', views.add_department, name='add_department'),
    path('scheduling', include('scheduling.urls')),
]
