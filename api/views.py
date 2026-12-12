
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student 
from .serializers import StudentSerializer
@api_view(['GET'])
def home(request):
    data = {
        "message": "Welcome to Nitin's Student API!",
        "framework": "Django REST Framework",
        "status": "Working Successfully"
    }

    return Response(data)
@api_view(['GET' ,'POST'])
def create_student(request):
    
    if request.method=='GET':
        students=Student.objects.all()
        serializer=StudentSerializer(students , many=True)
        return Response(serializer.data)
    elif(request.method=='POST'):
        serializer=StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)
    
@api_view(['GET'])
def get_student_by_id(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    except Student.DoesNotExist:
        return Response(
            {"error": "Student not found"},
            status=404
        )
@api_view(['PUT', 'PATCH'])
def update_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)

        serializer = StudentSerializer(student,data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)

        return Response(serializer.errors, status=400)

    except Student.DoesNotExist:
        return Response(
            {
                'error': 'Student Not Found!'
            },
            status=404
        )
        
@api_view(['DELETE'])
def delete_student(request,student_id):
    try:
        student=Student.objects.get(id=student_id)
        
        student.delete()
        return Response(
            {"message": "Student Deleted Successfully!"},
            status=200
        )
    except Student.DoesNotExist:
        return Response(
            {
            "error" :"Student Not Found"
            },
        status=404
        )