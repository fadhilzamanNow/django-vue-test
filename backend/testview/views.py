from rest_framework.decorators import api_view
from django.http import HttpResponse


@api_view(["POST"])
def api_home(request):
    print("HEAD : ", request.headers)

    return HttpResponse({"message": "Hello world"})


# Create your views here.
