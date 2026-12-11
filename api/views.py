
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def home(request):
    data = {
        "message": "Welcome to Nitin's Student API!",
        "framework": "Django REST Framework",
        "status": "Working Successfully"
    }

    return Response(data)
