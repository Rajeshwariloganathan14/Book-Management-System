from rest_framework import serializers
from . models import BookModel


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=BookModel
        fields=["id","title","author","published_date","isbn_number","number_of_pages"]

        def validate_number_of_pages(self,value):
            if value>0 :
                return value
            else:
                return serializers.ValidationError("number of pages is Not valid")