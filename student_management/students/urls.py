from django.urls import path
from .views import StudentListCreatedView,StudentsDetailView

urlpatterns = [
    path('students/', StudentListCreatedView.as_view(), name='student-list-create'),
    path('students/<int:pk>/', StudentsDetailView.as_view(),name='student-detail')
]