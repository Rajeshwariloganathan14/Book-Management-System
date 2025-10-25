from django.db import models

# Create your models here.
class BookModel(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=50)
    published_date=models.DateField(auto_now=True)
    isbn_number=models.CharField(max_length=10,unique=True)
    number_of_pages=models.IntegerField(default=0)

    def __str__(self):
        return f"{self.title}-{self.author}"
