from django.urls import path
from . import views

urlpatterns = [
    path("book/create",views.BookCreateView.as_view(),name="create books"),
    path("book/",views.ListBookView.as_view(),name="Book list"),
    path("book/update/",views.UpdateBookView.as_view(),name="Book update"),
    path("book/delete/",views.DeleteBookView.as_view(),name="Book delete"),
]
