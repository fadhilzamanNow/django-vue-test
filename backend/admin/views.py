from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import AdminSerializer, AdminLoginSerializer
from .models import Admin


# def index(request):
#     print(request.method)
#     if request.method == "GET":
#         return HttpResponse("GET")
#     elif request.method == "POST":
#         return HttpResponse("POST")
# AdminSerializer(request)
# return HttpResponse({"status": "Success fetched"})


@api_view(["POST"])
def createAdmin(request):
    serializer = AdminSerializer(data=request.data)
    print("Serializer is Valid : ", serializer.is_valid())
    print("Serializer Data ", type(serializer.data))
    if serializer.is_valid():
        admin = serializer.save()
        return Response(
            {
                "message": "Admin created successfully!",
                "admin": AdminSerializer(admin).data,
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
def loginAdmin(request):
    """
    Login admin with JWT
    POST /api/admin/login/
    """
    serializer = AdminLoginSerializer(data=request.data)

    if serializer.is_valid():
        # Get admin from validated data
        admin = serializer.validated_data["admin"]

        # Generate JWT tokens
        refresh = RefreshToken()
        refresh["admin_id"] = str(admin.id)
        refresh["username"] = admin.username

        return Response(
            {
                "message": "Login successful!",
                "admin": {
                    "id": str(admin.id),
                    "username": admin.username,
                    "email": admin.email,
                },
                "tokens": str(refresh.access_token),
            },
            status=status.HTTP_200_OK,
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
def refreshToken(request):
    from rest_framework_simplejwt.tokens import RefreshToken

    refresh_token = request.data.get("refresh")

    if not refresh_token:
        return Response(
            {"error": "Refresh token is required"}, status=status.HTTP_400_BAD_REQUEST
        )

    try:
        refresh = RefreshToken(refresh_token)
        return Response(
            {
                "access": str(refresh.access_token),
            },
            status=status.HTTP_200_OK,
        )
    except Exception as e:
        return Response(
            {"error": "Invalid or expired refresh token"},
            status=status.HTTP_401_UNAUTHORIZED,
        )


@api_view(["GET"])
def getAdminProfile(request):
    """
    Get current admin profile (Protected route)
    GET /api/admin/profile/

    This route is protected by JWT middleware.
    The middleware adds request.admin if token is valid.
    """
    # Access the admin object attached by middleware
    admin = request.admin

    return Response(
        {
            "id": str(admin.id),
            "username": admin.username,
            "email": admin.email,
            "created_at": admin.created_at,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def getAllAdmins(request):
    """
    Get all admins (Protected route)
    GET /api/admin/all/

    Returns list of all admins
    """
    # Fetch all admins from database
    admins = Admin.objects.all()

    # Serialize all admins
    serializer = AdminSerializer(admins, many=True)

    return Response(
        {
            "count": admins.count(),
            "admins": serializer.data,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["DELETE"])
def deleteAdmin(request, admin_id):
    """
    Delete an admin (Protected route)
    DELETE /api/admin/delete/<admin_id>/

    Example: DELETE /api/admin/delete/550e8400-e29b-41d4-a716-446655440000/
    """
    try:
        # Find the admin
        admin = Admin.objects.get(id=admin_id)

        # Store username before deletion
        username = admin.username

        # Delete the admin
        admin.delete()

        return Response(
            {
                "message": f"Admin '{username}' deleted successfully",
            },
            status=status.HTTP_200_OK,
        )

    except Admin.DoesNotExist:
        return Response(
            {"error": "Admin not found"},
            status=status.HTTP_404_NOT_FOUND,
        )


@api_view(["GET"])
def getAdminById(request, admin_id):
    """
    Get a specific admin by ID (Protected route)
    GET /api/admin/<admin_id>/

    Example: GET /api/admin/550e8400-e29b-41d4-a716-446655440000/
    """
    try:
        # Find the admin
        admin = Admin.objects.get(id=admin_id)

        # Serialize and return
        serializer = AdminSerializer(admin)

        return Response(serializer.data, status=status.HTTP_200_OK)

    except Admin.DoesNotExist:
        return Response(
            {"error": "Admin not found"},
            status=status.HTTP_404_NOT_FOUND,
        )


# Create your views here.
