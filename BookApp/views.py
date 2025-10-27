from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import generics

from . models import BookModel
from . serializers import BookSerializer
# Create your views here.
class BookCreateView(APIView):
    def post(self,request):
        data=request.data
        BookModel(
            title=data.get("title"),
            author=data.get("author"),
            published_date=data.get("published_date"),
            isbn_number=data.get("isbn_number"),
            number_of_pages=data.get("number_of_pages")
        ).save()
        return Response({"AddBook":"Successful"},status.HTTP_201_CREATED)
    
class ListBookView(APIView):
    def get(self,request):
        data=request.data
        if data.get("author"):
            book=BookModel.objects.filter(author=data.get("author")).first()
            if not book:
                return Response({"error":"book Notfound"},status.HTTP_404_NOT_FOUND)
            serializer=BookSerializer(book)
            return Response(serializer.data,status.HTTP_200_OK)
        else:
            books=BookModel.objects.all()
            if not books:
                return Response({"error":"book Notfound"},status.HTTP_404_NOT_FOUND)
            serializer=BookSerializer(book,many=True)
            return Response(serializer.data,status.HTTP_200_OK)

class UpdateBookView(APIView):
    def patch(self,request):
        data=request.data
        if data.get("published_date"):
            book=BookModel.objects.filter(author=data.get("author"),published_date=data.get("published_date")).first()
            if not book:
                return Response({"error":"book Notfound"},status.HTTP_404_NOT_FOUND)
            book.published_date=data.get("published_date")
        if data.get("number_of_pages"):
            book=BookModel.objects.filter(author=data.get("author"),number_of_pages=data.get("number_of_pages")).first()
            if not book:
                return Response({"error":"book Notfound"},status.HTTP_404_NOT_FOUND)
            book.published_date=data.get("published_date")
        return Response({"UpdateBook":"Successful"},status.HTTP_200_OK)

class DeleteBookView(APIView):
    def delete(self,request):
        data=request.data
        book=BookModel.objects.filter(author=data.get("author")).first()
        if not book:
            return Response({"error":"book Notfound"},status.HTTP_404_NOT_FOUND)
        book.delete()
        return Response({"DeleteBook":"Successful"},status.HTTP_200_OK)

    