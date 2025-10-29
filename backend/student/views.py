from django.shortcuts import render
from django.urls import path
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["POST"])
def create(request):
    if request.method == "POST" :
        return Response({"message" : "Success for POST"})


@api_view(["GET"])
def getId(request):
    if request.method == "GET" :
        return Response({"message" : "SUCCESS FOR GET"})

@api_view(["GET"])
def getAll(request):
    if request.method == "GET" : 
        return Response({"message" : "Success for getting specific ID"})
# Create your views here.
