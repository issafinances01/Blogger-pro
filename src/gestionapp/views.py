from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, BlogPost
from .forms import StudentForm, BlogPostForm

def accueil(request):
    students = Student.objects.all()
    blog_posts = BlogPost.objects.all()
    return render(request, 'index.html', {
        'students': students,
        'blog_posts': blog_posts
    })

def add_student(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('accueil')
    return render(request, 'add_student.html', {'form': form})

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('accueil')
    return render(request, 'update_student.html', {'form': form})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('accueil')

def add_blog_post(request):
    form = BlogPostForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('accueil')
    return render(request, 'add_blog_post.html', {'form': form})

def update_blog(request, id):
    blog = get_object_or_404(BlogPost, id=id)
    form = BlogPostForm(request.POST or None, request.FILES or None, instance=blog)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('accueil')
    return render(request, 'update_blog.html', {'form': form})

def delete_blog(request, id):
    blog = get_object_or_404(BlogPost, id=id)
    blog.delete()
    return redirect('accueil')