from django.db import models
from django.utils.text import slugify
import datetime
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, blank=True, null=True, editable=False)
    icon = models.CharField(max_length=20, default='📱')
    is_menu = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super(Category, self).save(*args, **kwargs)

    def __str__(self):
        return self.name

    def get_menu(self):
        return '✅ Menuda korinadi' if self.is_menu else '❌ Menuda korinmaydi'

    class Meta:
        verbose_name = 'Categoriya'
        verbose_name_plural = '1. Categoriyalar'


class Brand(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, blank=True, null=True, editable=False)
    image = models.ImageField(upload_to='brand_images/', null=True, blank=True)
    is_popular = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super(Brand, self).save(*args, **kwargs)

    def __str__(self):
        return self.name

    def get_image(self):
        if self.image:
            return self.image.url
        return None

    class Meta:
        verbose_name = 'Brend'
        verbose_name_plural = '2. Brendlar'


class Product(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, blank=True, null=True, editable=False)
    price = models.PositiveIntegerField(default=0)
    old_price = models.PositiveIntegerField(null=True, blank=True)
    short_description = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='product_images/')
    tags = models.CharField(max_length=200, blank=True)
    view_count = models.PositiveIntegerField(default=0, editable=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, related_name='products')
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, null=True, blank=True, related_name='products')
    is_popular = models.BooleanField(default=False)
    is_new = models.BooleanField(default=True)
    is_flash = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(Product, self).save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Mahsulot'
        verbose_name_plural = '3. Mahsulotlar'

    def increase_view_count(self):
        self.view_count += 1
        self.save()

    def get_desc(self):
        return self.description.split('\n')

    def short_desc(self):
        return self.short_description.split('\n')

    def get_tags(self):
        return self.tags.strip('#').split('#')

    def get_image(self):
        if self.image:
            return self.image.url
        return None

    def get_discount(self):
        if self.old_price and self.old_price > self.price:
            return int((self.old_price - self.price) * 100 / self.old_price)
        return 0

    def get_monthly(self):
        return int(self.price / 12)

class ProductImage(models.Model):
    ANGLE_CHOICES = (
        ("Kamera bloki", "Kamera bloki"),
        ("Yon qirra", "Yon qirra"),
        ("To'plam", "To'plam"),
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    title = models.CharField(
        max_length=60,
        choices=ANGLE_CHOICES,
        default="Kamera bloki",
        verbose_name="Rakurs nomi",
    )
    image = models.ImageField(upload_to='product_images/', verbose_name="Rasm")

    class Meta:
        verbose_name = "Qo'shimcha rasm"
        verbose_name_plural = "Qo'shimcha rasmlar (Kamera bloki, Yon qirra, To'plam)"

    def __str__(self):
        return f"{self.product.title} — {self.title}"


class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, blank=True, null=True, editable=False)
    short_description = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='post_images/')
    created_at = models.DateTimeField(auto_now_add=True)
    tags = models.CharField(max_length=200)
    view_count = models.PositiveIntegerField(default=0, editable=False)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(Post, self).save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = '4. Yangilik va bloglar'

    def increase_view_count(self):
        self.view_count += 1
        self.save()

    def get_desc(self):
        return self.description.split('\n')

    def short_desc(self):
        return self.short_description.split('\n')

    def get_tags(self):
        return self.tags.strip('#').split('#')

    def get_image(self):
        if self.image:
            return self.image.url
        return None

    def get_created(self):
        created = self.created_at
        if not hasattr(created, 'hour'):
            created = datetime.datetime.combine(created, datetime.time.min)
        if created.tzinfo is not None:
            created = created.replace(tzinfo=None)
        now = datetime.datetime.now()
        minut = int((now - created).total_seconds() // 60)
        if minut < 2:
            return 'Hozirgina'
        elif 2 <= minut < 60:
            return f'{int(minut)} min ago'
        elif 60 <= minut < 24 * 60:
            return f'{created.strftime("%H:%M")}'
        else:
            return created.strftime('%H:%M / %d.%m.%Y')


class Comment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True, related_name='comments')
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    is_sub = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if self.parent:
            self.is_sub = True
        super(Comment, self).save(*args, **kwargs)

    def get_created(self):
        return self.created_at.strftime('%H:%M / %d.%m.%Y')

    def __str__(self):
        return f'{self.user} | {self.message}'

    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = '5. Comments'


class Order(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    delivery = models.CharField(max_length=50, default='Kuryer')
    payment = models.CharField(max_length=50, default='Naqd')
    comment = models.TextField(blank=True, null=True)
    total_price = models.PositiveIntegerField(default=0)
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.full_name} | {self.phone}'

    class Meta:
        verbose_name = 'Buyurtma'
        verbose_name_plural = '6. Buyurtmalar'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=200)
    price = models.PositiveIntegerField(default=0)
    qty = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.title} x {self.qty}'


class Contact(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, null=True, blank=True)
    phone = models.CharField(max_length=15)
    message = models.TextField()
    is_contacted = models.BooleanField(default=False)
    is_trash = models.BooleanField(default=False)
    slug = models.SlugField(max_length=200, null=True, blank=True)

    def __str__(self):
        return f'{self.user} | {self.message}'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.phone)
        super(Contact, self).save(*args, **kwargs)

    class Meta:
        verbose_name = 'Contact'
        verbose_name_plural = '7. Contacts'


class Subscribe(models.Model):
    email = models.EmailField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.email}'