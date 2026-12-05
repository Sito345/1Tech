from django.urls import path
from .views import index, category, contact, search, view


urlpatterns = [
    path('', index, name='index'),
    path('category/', category, name='category_all'),
    path('category/<slug:slug>/', category, name='category'),
    path('contact/', contact, name='contact'),
    path('search/', search, name='search'),
    path('view/', view, name='view_default'),
    path('view/<slug:slug>/', view, name='view'),
]