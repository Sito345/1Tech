from django.shortcuts import render
from app1.models import Category, Post, Comment, Contact
from django.db.models import Q

def category(request):
    ctx = {}
    return render(request, 'category.html', ctx)



def contact(request):
    ctx = {}
    return render(request, 'contact.html', ctx)



def index(request):
    categories = Category.objects.filter(is_menu=True)
    post = Post.objects.all().order_by('-id')
    actual = post.filter(
        Q(title__icontains='actual') | 
        Q(short_description__icontains='actual') |
        Q(description__icontains='actual')

    )[:3]
    ctx = {}
    return render(request, 'index.html', ctx)



def search(request):
    ctx = {}
    return render(request, 'search.html', ctx)




def view(request):
    ctx = {}
    return render(request, 'view.html', ctx)



