from django.db import models
from datetime import date

class Student(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    roll_no = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Book(models.Model):
    book_number = models.CharField(max_length=20)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    total_copies = models.IntegerField()
    available_copies = models.IntegerField()

    def __str__(self):
        return self.title


class Borrow(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrow_date = models.DateField(default=date.today)
    return_date = models.DateField(null=True, blank=True)

    @property
    def fine(self):
        if self.return_date:
            days = (self.return_date - self.borrow_date).days
            if days > 7:
                return (days - 7) * 10
        return 0
