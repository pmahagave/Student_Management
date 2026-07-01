from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Q
from .models import Student
from .serializers import StudentSerializer

# ============================================
# 1. GET - Get all students
# ============================================
@api_view(['GET'])
def get_students(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response({
        'status': 'success',
        'data': serializer.data,
        'count': students.count()
    })

# ============================================
# 2. GET - Get single student
# ============================================
@api_view(['GET'])
def get_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        serializer = StudentSerializer(student)
        return Response({
            'status': 'success',
            'data': serializer.data
        })
    except Student.DoesNotExist:
        return Response({
            'status': 'error',
            'message': 'Student not found'
        }, status=status.HTTP_404_NOT_FOUND)

# ============================================
# 3. POST - Create student
# ============================================
@api_view(['POST'])
def create_student(request):
    serializer = StudentSerializer(data=request.data)
    
    if serializer.is_valid():
        student = serializer.save()
        return Response({
            'status': 'success',
            'message': 'Student created successfully',
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)
    
    return Response({
        'status': 'error',
        'message': 'Validation failed',
        'errors': serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)

# ============================================
# 4. PUT - Update student
# ============================================
@api_view(['PUT'])
def update_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        serializer = StudentSerializer(student, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': 'Student updated successfully',
                'data': serializer.data
            })
        
        return Response({
            'status': 'error',
            'message': 'Validation failed',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Student.DoesNotExist:
        return Response({
            'status': 'error',
            'message': 'Student not found'
        }, status=status.HTTP_404_NOT_FOUND)

# ============================================
# 5. DELETE - Delete student
# ============================================
@api_view(['DELETE'])
def delete_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        student.delete()
        return Response({
            'status': 'success',
            'message': f'Student deleted successfully'
        })
    except Student.DoesNotExist:
        return Response({
            'status': 'error',
            'message': 'Student not found'
        }, status=status.HTTP_404_NOT_FOUND)

# ============================================
# 6. SEARCH - Search students
# ============================================
@api_view(['GET'])
def search_students(request):
    search_term = request.query_params.get('q', '')
    
    if not search_term:
        return get_students(request)
    
    students = Student.objects.filter(
        Q(first_name__icontains=search_term) |
        Q(last_name__icontains=search_term) |
        Q(email__icontains=search_term) |
        Q(roll_no__icontains=search_term) |
        Q(course__icontains=search_term)
    )
    
    serializer = StudentSerializer(students, many=True)
    return Response({
        'status': 'success',
        'data': serializer.data,
        'count': students.count(),
        'search_term': search_term
    })

# ============================================
# 7. STATS - Get statistics
# ============================================
@api_view(['GET'])
def get_stats(request):
    total = Student.objects.count()
    
    courses = {}
    for student in Student.objects.all():
        course = student.get_course_display()
        courses[course] = courses.get(course, 0) + 1
    
    return Response({
        'status': 'success',
        'data': {
            'total_students': total,
            'courses': courses
        }
    })

# ============================================
# 8. DELETE ALL - Delete all students
# ============================================
@api_view(['DELETE'])
def delete_all_students(request):
    count = Student.objects.count()
    Student.objects.all().delete()
    return Response({
        'status': 'success',
        'message': f'{count} students deleted successfully'
    })

# ============================================
# 9. TEST - Test API
# ============================================
@api_view(['GET'])
def test_api(request):
    return Response({
        'status': 'success',
        'message': 'Student Management API is working!',
        'version': '1.0.0',
        'fields': ['first_name', 'last_name', 'email', 'roll_no', 'course']
    })