from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Student
from .serializers import StudentSerializer

class StudentListCreatedView(APIView):

    def get(self, request):
        students = Student.objects.all().order_by('-created_at')
        serializer = StudentSerializer(students, many= True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentsDetailView(APIView):
    def get(self, request,pk):
        student = get_object_or_404(Student,pk=pk)
        serializer = StudentSerializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def put(self,request,pk):
        student = get_object_or_404(Student, pk=pk)
        serializer = StudentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request,pk):
        student = get_object_or_404(Student,pk=pk)
        serializer = StudentSerializer(student,data=request.data,partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk):
        student = get_object_or_404(Student,pk=pk)
        student.delete()
        return Response(
            {"message":"Student delete successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )