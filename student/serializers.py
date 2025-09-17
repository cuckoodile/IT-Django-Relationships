from rest_framework import serializers
from .models import Student, Course, CourseType
from common.text import Sanitize

class CourseTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseType
        fields = ['id', 'name']

    def create(self, validated_data):
        validated_data['name'] = Sanitize(validated_data.get('name', ''))

        print("Creating Course Type with:", validated_data)
        return CourseType.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.name = Sanitize(validated_data.get('name', instance.name))
        instance.save()
        print("Updated CourseType:", instance.name)
        return instance


class CourseSerializer(serializers.ModelSerializer):
    # students = Course.objects.prefetch_related('students')

    class Meta:
        model = Course
        # fields = ['id', 'name', 'type', 'students']
        fields = ['id', 'name', 'type']
        depth = 1

    def create(self, validated_data):
        validated_data['name'] = Sanitize(validated_data.get('name', ''))

        print("Creating Course with:", validated_data)
        return Course.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.name = Sanitize(validated_data.get('name', instance.name))
        instance.type = Sanitize(validated_data.get('type', instance.type))
        instance.save()
        print("Updated Course:", instance.name)
        return instance


class StudentSerializer(serializers.ModelSerializer):
    course = serializers.PrimaryKeyRelatedField(queryset=Course.objects.all())

    class  Meta:
        model = Student
        fields = ['id', 'first_name', 'middle_name', 'last_name', 'age', 'course']
        depth = 2

    def create(self, validated_data):
        validated_data['first_name'] = Sanitize(validated_data.get('first_name', ''))
        validated_data['middle_name'] = Sanitize(validated_data.get('middle_name', ''))
        validated_data['last_name'] = Sanitize(validated_data.get('last_name', ''))

        print("Creating Student with:", validated_data)
        return Student.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.first_name = Sanitize(validated_data.get('first_name', instance.first_name))
        instance.middle_name = Sanitize(validated_data.get('middle_name', instance.middle_name))
        instance.last_name = Sanitize(validated_data.get('last_name', instance.last_name))
        instance.age = validated_data.get('age', instance.age)
        instance.course = validated_data.get('course', instance.course)
        instance.save()
        print("Updated Student:", instance)
        return instance