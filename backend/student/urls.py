from django.urls import path
from .views import getAll,create

urlpatterns = [
    path("/", getAll),
    path("/create", create)
]