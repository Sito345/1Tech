from django.db import models
from django.utils.text import slugify
import datetime
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, blank=True, null=True, editable=False)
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



class Post(models.Model):
    title = models.CharField(max_length=200)
    short_description = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='post_images/')
    created_at = models.DateTimeField(auto_now_add=True)
    tags = models.CharField(max_length=200)
    view_count = models.PositiveIntegerField(default=0, editable=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, related_name='posts')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(Post, self).save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = '2. Postlar'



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
        import datetime
        created = self.created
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



class NewImage(models.Model):
    new = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='post_images/')


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True, blank=True)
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
        return f'{self.user} |  {self.message}'


    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = '3. Comments'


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
        verbose_name_plural = '4. Contacts'
    




class Subscribe(models.Model):
    email = models.EmailField()
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return f'{self.email}'



