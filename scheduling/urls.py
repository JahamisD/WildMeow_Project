from django.urls import path
from . import views

urlpatterns = [
    path('addSched', views.AddSchedView.as_view(), name='addSched'),
    path('', views.pageView.as_view(), name='index'),
]