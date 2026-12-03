from django.shortcuts import render
from app1.models import Category, Post, Comment, Contact
from django.db.models import Q

def category(request, slug):
    categories = Category.objects.filter(is_menu=True)
    one_ctg = Category.objects.filter(slug=slug).first()
    post = Post.objects.filter(category=one_ctg).order_by('-id')


    ctx = {
        'categories': categories,
        'one_ctg': one_ctg,
        'post': post
    }
    return render(request, 'category.html', ctx)



def contact(request):
    categories = Category.objects.filter(is_menu=True)
    ctx = {
        'categories': categories
    }


    # if request.POST:
    #     data = request.POST
    #     form = ContactFrom(data)
    #     if form.is_valid():
    #         form.save()
    #         ctx['success'] = 'Murojaat yuborildi'
    #         send_contact_message()
    #         ctx['javob'] = 'Murojaat yuborildi'
    #     else:
    #         print(">>>", form.errors)
    #     return render(request, 'contact.html', ctx)


    return render(request, 'contact.html', ctx)



def index(request):
    categories = Category.objects.filter(is_menu=True)
    post = Post.objects.all().order_by('-id')
    actual = post.filter(
        Q(title__icontains='actual') | 
        Q(short_description__icontains='actual') |
        Q(description__icontains='actual')

    )[:3]



    ctx = {
        'categories': categories,
        'actual': actual
    }
    return render(request, 'index.html', ctx)



def search(request):
    categories = Category.objects.filter(is_menu=True)


    ctx = {
        'categories': categories
    }
    return render(request, 'search.html', ctx)




def view(request):
    ctx = {}
    return render(request, 'view.html', ctx)



