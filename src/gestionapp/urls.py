from django.contrib import admin
from django.urls import path
from .views import accueil, add_student, add_blog_post, delete_student,update_student,delete_blog,update_blog

urlpatterns = [
    path('', accueil, name='accueil'),
    path('add-student/', add_student, name='add_student'),
    path('add-blog/', add_blog_post, name='add_blog_post'),
    path('update-student/<int:id>/', update_student, name='update_student'),
    path('delete-student/<int:id>/', delete_student, name='delete_student'),
    path('update-blog/<int:id>/', update_blog, name='update_blog'),
    path('delete-blog/<int:id>/', delete_blog, name='delete_blog'),
]
