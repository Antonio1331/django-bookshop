from django.shortcuts import render, get_object_or_404
from .models import Genre, Book, Genre

def home(request):
    genres = Genre.objects.all()
    books = Book.objects.all()
    return render(
        request,
        "store/home.html",
        {
            "genres": genres,
            "books": books
        }
    )


def genre_detail(request, pk):
    genre = get_object_or_404(Genre, pk=pk)
    return render(request, "store/html/genre_detail.html", {"genre": genre})

