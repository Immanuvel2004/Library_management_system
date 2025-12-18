from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
from django.db.models import Q

from .models import Book, Student, Borrow
from .forms import BookForm, StudentForm, BorrowForm


# LOGIN
def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('dashboard')
        return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# DASHBOARD
@login_required
def dashboard(request):
    context = {
        'total_books': Book.objects.count(),
        'total_students': Student.objects.count(),
        'issued_books': Borrow.objects.filter(return_date__isnull=True).count()
    }
    return render(request, 'dashboard.html', context)


# BOOKS
@login_required
def add_book(request):
    form = BookForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'add_book.html', {'form': form})


@login_required
def book_list(request):
    q = request.GET.get('q')
    books = Book.objects.all()
    if q:
        books = books.filter(
            Q(book_number__icontains=q) |
            Q(title__icontains=q) |
            Q(author__icontains=q)
        )
    return render(request, 'book_list.html', {'books': books})


@login_required
def delete_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if Borrow.objects.filter(book=book, return_date__isnull=True).exists():
        return redirect('book_list')
    book.delete()
    return redirect('book_list')


# STUDENTS
@login_required
def add_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'add_student.html', {'form': form})


@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


@login_required
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if Borrow.objects.filter(student=student, return_date__isnull=True).exists():
        return redirect('student_list')
    student.delete()
    return redirect('student_list')


# ISSUE / RETURN
@login_required
def issue_book(request):
    form = BorrowForm(request.POST or None)
    if form.is_valid():
        borrow = form.save()
        borrow.book.available_copies -= 1
        borrow.book.save()
        return redirect('borrow_list')
    return render(request, 'issue_book.html', {'form': form})


@login_required
def borrow_list(request):
    borrows = Borrow.objects.all()
    return render(request, 'borrow_list.html', {'borrows': borrows})


@login_required
def return_book(request, borrow_id):
    borrow = get_object_or_404(Borrow, id=borrow_id)
    borrow.return_date = now().date()
    borrow.save()

    borrow.book.available_copies += 1
    borrow.book.save()
    return redirect('borrow_list')
