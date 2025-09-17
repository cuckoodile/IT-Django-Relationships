from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import CourseTypeSerializer, CourseSerializer, StudentSerializer
from .models import CourseType, Course, Student

# Create your views here.

#  ================================== Course Type Views ================================== #
class CourseTypeListCreateView(APIView):
    def get(self, request):
        course_types = CourseType.objects.all()
        serializer = CourseTypeSerializer(course_types, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = CourseTypeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            print(f"Course Type created successfully!")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        print("Course Type creation failed!", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class CourseTypeDetailsView(APIView):
    def get(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            course_type = CourseType.objects.get(pk=pk)
        except CourseType.DoesNotExist:
            return Response({'error': 'Course Type not found!'}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseTypeSerializer(course_type)
        return Response(serializer.data)

    def patch(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            course_type = CourseType.objects.get(pk=pk)
        except CourseType.DoesNotExist:
            return Response({'error': 'Course Type not found!'}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseTypeSerializer(course_type, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            course_type = CourseType.objects.get(pk=pk)
        except CourseType.DoesNotExist:
            return Response({'error': 'Course Type not found!'}, status=status.HTTP_404_NOT_FOUND)

        course_name = course_type.name
        course_type.delete()
        print(f"Course Type '{course_name}' (ID {pk}) deleted successfully.")
        return Response(
            {'message': f"Course Type '{course_name}' (ID {pk}) deleted successfully."},
            status=status.HTTP_204_NO_CONTENT
        )

    

#  ================================== Course Views ================================== #
class CourseListCreateView(APIView):
    def get(self, request):
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data) 
    
    def post(self, request):
        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            print(f"Course created successfully!")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        print("Course creation failed!", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class CourseDetailsView(APIView):
    def get(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({'error': 'Course not found!'}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course)
        return Response(serializer.data)

    def patch(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({'error': 'Course not found!'}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return Response({'error': 'Course not found!'}, status=status.HTTP_404_NOT_FOUND)

        course_name = str(course)
        course.delete()
        return Response({'message': f'Course {course_name} ID: {pk} deleted successfully.'}, status=status.HTTP_204_NO_CONTENT)



#  ================================== Student Views ================================== #
class StudentListCreateView(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            print(f"Student created successfully!")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        print("Student creation failed!", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class StudentDetailsView(APIView):
    def get(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found!'}, status=status.HTTP_404_NOT_FOUND)

        serializer = StudentSerializer(student)
        return Response(serializer.data)

    def patch(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found!'}, status=status.HTTP_404_NOT_FOUND)

        serializer = StudentSerializer(student, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        if not pk:
            return Response({'error': 'No ID instance provided!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found!'}, status=status.HTTP_404_NOT_FOUND)

        student_name = str(student)
        student.delete()

        return Response({'message': f'Student {student_name} ID: {pk} deleted successfully.'}, status=status.HTTP_204_NO_CONTENT)
