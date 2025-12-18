from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('add-book/', views.add_book, name='add_book'),
    path('books/', views.book_list, name='book_list'),
    path('delete-book/<int:book_id>/', views.delete_book, name='delete_book'),

    path('add-student/', views.add_student, name='add_student'),
    path('students/', views.student_list, name='student_list'),
    path('delete-student/<int:student_id>/', views.delete_student, name='delete_student'),

    path('issue-book/', views.issue_book, name='issue_book'),
    path('borrow-list/', views.borrow_list, name='borrow_list'),
    path('return-book/<int:borrow_id>/', views.return_book, name='return_book'),
]
