from django.shortcuts import render, redirect
from django.db.models import Q
from app1.models import Category, Brand, Product, Post, Comment, Order, OrderItem, Contact, Subscribe
import json
from .telegram import send_order_notification, send_contact_notification


def index(request):
    categories = Category.objects.filter(is_menu=True)
    brands = Brand.objects.filter(is_popular=True)[:8]
    flash_products = Product.objects.filter(is_flash=True).order_by('-id')[:3]
    popular_products = Product.objects.filter(is_popular=True).order_by('-id')[:8]
    new_products = Product.objects.filter(is_new=True).order_by('-id')[:4]
    posts = Post.objects.all().order_by('-id')[:3]

    if request.method == 'POST' and request.POST.get('email'):
        email = request.POST.get('email').strip()
        if not Subscribe.objects.filter(email=email).exists():
            Subscribe.objects.create(email=email)
        return redirect('index')

    ctx = {
        'categories': categories,
        'brands': brands,
        'flash_products': flash_products,
        'popular_products': popular_products,
        'new_products': new_products,
        'posts': posts,
    }
    return render(request, 'index.html', ctx)


def category(request, slug=None):
    categories = Category.objects.filter(is_menu=True)
    brands = Brand.objects.all()
    one_ctg = None
    products = Product.objects.all().order_by('-id')

    if slug:
        one_ctg = Category.objects.filter(slug=slug).first()
        if one_ctg:
            products = products.filter(category=one_ctg)

    brand_slug = request.GET.get('brand')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    sort = request.GET.get('sort')

    if brand_slug:
        products = products.filter(brand__slug=brand_slug)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    if sort == 'asc':
        products = products.order_by('price')
    elif sort == 'desc':
        products = products.order_by('-price')
    elif sort == 'pop':
        products = products.order_by('-view_count')

    ctx = {
        'categories': categories,
        'brands': brands,
        'one_ctg': one_ctg,
        'products': products,
    }
    return render(request, 'category.html', ctx)


def view(request, slug=None):
    categories = Category.objects.filter(is_menu=True)
    if slug:
        product = Product.objects.filter(slug=slug).first()
    else:
        product = Product.objects.order_by('-id').first()

    if product:
        product.increase_view_count()
        comments = Comment.objects.filter(product=product, is_sub=False).order_by('-id')
        related = Product.objects.filter(category=product.category).exclude(id=product.id).order_by('-id')[:4]
    else:
        comments = []
        related = []

    if request.method == 'POST' and product:
        message = request.POST.get('message')
        if message:
            Comment.objects.create(
                product=product,
                user=request.user if request.user.is_authenticated else None,
                message=message
            )
            return redirect('view', slug=product.slug)

    ctx = {
        'categories': categories,
        'product': product,
        'comments': comments,
        'related': related,
    }
    return render(request, 'view.html', ctx)


def search(request):
    categories = Category.objects.filter(is_menu=True)
    q = request.GET.get('q', '').strip()
    cat = request.GET.get('cat', '')
    products = Product.objects.all().order_by('-id')

    if q:
        products = products.filter(
            Q(title__icontains=q) |
            Q(short_description__icontains=q) |
            Q(description__icontains=q) |
            Q(tags__icontains=q) |
            Q(brand__name__icontains=q)
        )

    if cat:
        products = products.filter(category__slug=cat)

    ctx = {
        'categories': categories,
        'products': products,
        'q': q,
    }
    return render(request, 'search.html', ctx)

def contact(request):
    categories = Category.objects.filter(is_menu=True)

    ctx = {
        'categories': categories,
    }

    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        if form_type == 'order':
            full_name = request.POST.get('full_name')
            phone = request.POST.get('phone')
            address = request.POST.get('address')
            delivery = request.POST.get('delivery', 'Kuryer')
            payment = request.POST.get('payment', 'Naqd')
            comment = request.POST.get('comment', '')
            cart_data = request.POST.get('cart_json', '[]')

            try:
                items = json.loads(cart_data)
            except Exception:
                items = []

            total = sum(int(i.get('price', 0)) * int(i.get('qty', 1)) for i in items)

            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                full_name=full_name,
                phone=phone,
                address=address,
                delivery=delivery,
                payment=payment,
                comment=comment,
                total_price=total
            )

            for i in items:
                prod = Product.objects.filter(title=i.get('name')).first()
                OrderItem.objects.create(
                    order=order,
                    product=prod,
                    title=i.get('name', ''),
                    price=int(i.get('price', 0)),
                    qty=int(i.get('qty', 1))
                )

            send_order_notification(order, items)
            ctx['order_success'] = f"Buyurtmangiz qabul qilindi! Raqami: #{order.id}"

        else:
            phone = request.POST.get('phone')
            message = request.POST.get('message')
            if phone and message:
                contact_obj = Contact.objects.create(
                    user=request.user if request.user.is_authenticated else None,
                    phone=phone,
                    message=message
                )
                send_contact_notification(contact_obj)
                ctx['success'] = 'Murojaat yuborildi'

    return render(request, 'contact.html', ctx)