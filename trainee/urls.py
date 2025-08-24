from django.urls import path
from . import views

urlpatterns = [
    path('', views.trainee_list, name='trainee_list'),
    path('add/', views.trainee_add, name='trainee_add'),
    path('edit/<int:pk>/', views.trainee_edit, name='trainee_edit'),
    path('delete/<int:pk>/', views.trainee_delete, name='trainee_delete'),
    path('register/', views.register, name='register'),
]
