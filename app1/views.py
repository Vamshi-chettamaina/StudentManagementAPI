from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Student
from .serializers import StudentSerializer

# Get all students and create a new student
class StudentListCreateAPIView(generics.ListCreateAPIView):

    queryset = Student.objects.all().order_by('id')

    serializer_class = StudentSerializer


# Get, update and delete a particular student
class StudentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Student.objects.all()

    serializer_class = StudentSerializer

