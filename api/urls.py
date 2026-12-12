
from django.urls import path
from .views import create_student, home
from .views import get_student_by_id
from .views import update_student
from .views import delete_student
urlpatterns = [
    path('', home, name='home'),
    path('students/', create_student, name='create_student'),
    path('students/', create_student, name='get_students'),
    path('students/<int:student_id>/', get_student_by_id, name='get_student_by_id'),
    path('students/<int:student_id>/update/',
    update_student,
    name='update_student'
    ),
    path('students/<int:student_id>/delete/', delete_student, name='delete_student'),
]
