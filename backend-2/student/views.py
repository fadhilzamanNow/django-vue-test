from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import StudentSerializer
from rest_framework.exceptions import ValidationError
@api_view(["GET"])
def getAll(request):
    if request.method == "GET":
        return Response({"message" : "All student has been fetched"})
    
@api_view(["POST"])
def create(request):
    student = StudentSerializer(data = request.data)
    print("Done")
    if student.is_valid():
        print("ok")
        student.save()
        return Response({"message" : "Create student success", "user" : student})
       


    


# Create your views here.
