import jwt
from django.conf import settings
from django.http import JsonResponse
from .models import Admin


class JWTAuthenticationMiddleware:
    """
    Middleware to authenticate requests using JWT token

    How it works:
    1. Checks if route needs authentication (you can customize this)
    2. Extracts JWT from Authorization header
    3. Verifies the token
    4. Adds admin object to request
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # List of paths that DON'T require authentication
        public_paths = [
            "/api/admin/register",
            "/api/admin/login",
        ]

        # Check if current path is public
        if request.path in public_paths:
            # Allow access without token
            return self.get_response(request)

        # For protected routes, check JWT token
        auth_header = request.META.get("HTTP_AUTHORIZATION", "")

        if not auth_header:
            return JsonResponse(
                {"error": "Authentication required. Please provide a token."},
                status=401,
            )

        # Extract token from "Bearer <token>"
        try:
            token_type, token = auth_header.split(" ")

            if token_type.lower() != "bearer":
                return JsonResponse(
                    {"error": "Invalid token type. Use Bearer token."}, status=401
                )

        except ValueError:
            return JsonResponse(
                {"error": "Invalid authorization header format. Use: Bearer <token>"},
                status=401,
            )

        # Verify and decode token
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])

            # Get admin from database
            admin_id = payload.get("admin_id")
            if not admin_id:
                return JsonResponse({"error": "Invalid token payload"}, status=401)

            try:
                admin = Admin.objects.get(id=admin_id)
                # Attach admin to request object
                request.admin = admin

            except Admin.DoesNotExist:
                return JsonResponse({"error": "Admin not found"}, status=401)

        except jwt.ExpiredSignatureError:
            return JsonResponse({"error": "Token has expired"}, status=401)
        except jwt.InvalidTokenError:
            return JsonResponse({"error": "Invalid token"}, status=401)

        # Token is valid, continue to view
        response = self.get_response(request)
        return response
