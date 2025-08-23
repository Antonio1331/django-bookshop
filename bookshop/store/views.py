from django.shortcuts import render, get_object_or_404
from .models import Book, Genre


def home(request):
    books = Book.objects.all()
    return render(request, "store/home.html", {"books": books})


def book_list(request, slug=None):
    genres = Genre.objects.all()
    active_genre = None
    books = Book.objects.filter(available=True)

    if slug:
        active_genre = get_object_or_404(Genre, slug=slug)
        books = books.filter(genre=active_genre)

    return render(request, "store/book_list.html", {
        "genres": genres,
        "active_genre": active_genre,
        "books": books
    })


def book_detail(request, pk):
    genres = Genre.objects.all()
    book = get_object_or_404(Book, pk=pk, available=True)

    return render(request, "store/book_detail.html", {
        "genres": genres,
        "book": book
    })

