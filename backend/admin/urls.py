from django.urls import path
from . import views

urlpatterns = [
    path("register", views.createAdmin, name="createAdmin"),
    path("login", views.loginAdmin, name="loginAdmin"),
    path("refresh", views.refreshToken, name="refreshToken"),
    path("profile", views.getAdminProfile, name="getAdminProfile"),
    path("all", views.getAllAdmins, name="getAllAdmins"),
    path("<str:admin_id>/", views.getAdminById, name="getAdminById"),
    path("delete/<str:admin_id>/", views.deleteAdmin, name="deleteAdmin"),
]
