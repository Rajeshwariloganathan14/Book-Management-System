from django.urls import path
from . import views

urlpatterns = [
    path("books/",views.BookCreateListView.as_view(),name="List create books"),
    path("books/<int:pk>/",views.BookUpdateRetrieveDestroyView.as_view(),name="Book updata/delete/retrieve")
]
