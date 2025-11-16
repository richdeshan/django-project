from django.urls import path
from . import views

#define a list from url patterns

urlpatterns = [
    path('', views.index)
]
