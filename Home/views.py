from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Book
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST

# HOME PAGE
@login_required(login_url='signin')
def index(request):
    books = Book.objects.all()
    return render(request, 'index.html', {'books': books})


@login_required(login_url='signin')
@user_passes_test(lambda u: u.is_staff or u.is_superuser)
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




def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'signup.html', {
                'error': 'Passwords do not match'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(
            username=username,
            password=password
        )
        return redirect('signin')   # ✅ redirect ONLY after successful signup

    return render(request, 'signup.html')  # ✅ this MUST exist




@login_required(login_url='signin')
def index(request):
    books = Book.objects.all()
    return render(request, 'index.html', {'books': books})


@login_required(login_url='signin')
@user_passes_test(lambda u: u.is_staff)
def manager(request):
    books = Book.objects.all()
    return render(request, 'manager.html', {'books': books})


def signin(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('manager' if user.is_staff else 'index')

        return render(request, 'signin.html', {'error': 'Invalid credentials'})

    return render(request, 'signin.html')

@require_POST
def logout_view(request):
    logout(request)
    return redirect('signin')

 