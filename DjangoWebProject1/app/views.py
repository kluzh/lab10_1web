from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout
from datetime import datetime
from .forms import FeedbackForm
from .models import Blog, Comment
from .forms import CommentForm
from .forms import FeedbackForm, CommentForm, BlogForm
from .models import Blog, Comment

def index(request):
    return render(request, "index.html")

def projects(request):
    return render(request, "projects.html")

def links(request):
    return render(request, "links.html")

def pool(request):
    form = None
    data = None

    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            data = dict()
            data['name'] = form.cleaned_data['name']
            data['rating'] = form.cleaned_data['rating']
            data['wishes'] = form.cleaned_data['wishes']
            device_choices = dict(form.fields['device'].choices)
            data['device_display'] = device_choices.get(form.cleaned_data['device'])
            liked_choices = dict(form.fields['liked_sections'].choices)
            data['liked'] = [
                liked_choices.get(item) 
                for item in form.cleaned_data['liked_sections']
            ]
            form = None 
    else:
        form = FeedbackForm()


    return render(request, 'pool.html', {'form': form, 'data': data})
def registration(request):
    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        if regform.is_valid():
            reg_f = regform.save(commit=False)
            reg_f.is_staff = False
            reg_f.is_active = True
            reg_f.is_superuser = False
            reg_f.date_joined = datetime.now()
            reg_f.last_login = datetime.now()
            reg_f.save()
            return redirect('index')
    else:
        regform = UserCreationForm()
    return render(request, 'registration.html', {'regform': regform})


def logout_view(request):
    logout(request)
    return redirect('index')
def blog(request):
    posts = Blog.objects.all().order_by('-posted')
    return render(request, 'blog.html', {'posts': posts})
def blogpost(request, parametr):
    post_1 = Blog.objects.get(id=parametr)
    
    # Сортировка по убыванию даты (-date)
    comments = Comment.objects.filter(post=parametr).order_by('-date') 
    
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user
            comment_f.date = datetime.now()
            comment_f.post = post_1
            comment_f.save()
            return redirect('blogpost', parametr=post_1.id)
    else:
        form = CommentForm()
        
    return render(request, 'blogpost.html', {
        'post_1': post_1, 
        'comments': comments, 
        'form': form
    })
def newpost(request):
    if not request.user.is_superuser:
        return redirect('index') # Доступ только для админа

    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES) # ОБЯЗАТЕЛЬНО request.FILES
        if form.is_valid():
            post_f = form.save(commit=False)
            post_f.posted = datetime.now()
            post_f.author = request.user
            post_f.save()
            return redirect('blog')
    else:
        form = BlogForm()
    
    return render(request, 'newpost.html', {'form': form})


def videopost(request):
    return render(request, 'videopost.html')