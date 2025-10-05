# library/views.py
from django.shortcuts import render
from .models import Book, Category

def index(request):
    books = Book.objects.select_related('author').prefetch_related('categories').all()
    categories = Category.objects.all()
    return render(request, 'library/index.html', {'books': books, 'categories': categories})
