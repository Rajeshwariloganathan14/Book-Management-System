from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import generics

from . models import BookModel
from . serializers import BookSerializer
# Create your views here.

class BookCreateListView(generics.ListCreateAPIView):
    queryset=BookModel.objects.all()
    serializer_class=BookSerializer

class BookUpdateRetrieveDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset=BookModel.objects.all()
    serializer_class=BookSerializer
    
    