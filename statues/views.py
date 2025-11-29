from django.shortcuts import render
from rest_framework import viewsets
from .models import Statue
from .serializers import StatueSerializer
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the home page!")

class StatueViewSet(viewsets.ModelViewSet):
    queryset = Statue.objects.all()
    serializer_class = StatueSerializer

