from django.shortcuts import render, redirect, get_object_or_404
from .models import Book

def index(request):
    books = Book.objects.all()
    return render(request, 'index.html', {'books': books})


def manager(request):
    books = Book.objects.all()
    edit_book = None

    book_id = request.GET.get('edit')
    if book_id:
        edit_book = get_object_or_404(Book, id=book_id)

    if request.method == "POST":

        # DELETE
        if 'delete_book' in request.POST:
            book = get_object_or_404(Book, id=request.POST.get('delete_book'))
            book.delete()
            return redirect('manager')

        # ADD / UPDATE
        book_id = request.POST.get('book_id')
        if book_id:
            book = get_object_or_404(Book, id=book_id)
            book.title = request.POST.get('title')
            book.author = request.POST.get('author')
            book.description = request.POST.get('description')
            book.save()
        else:
            Book.objects.create(
                title=request.POST.get('title'),
                author=request.POST.get('author'),
                description=request.POST.get('description')
            )

        return redirect('manager')

    return render(request, 'manager.html', {
        'books': books,
        'edit_book': edit_book
    })
