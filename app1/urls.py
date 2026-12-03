from django.urls import path
from .views import index, category, contact, search, view



urlpatterns = [
    path('', index, name='index'),
    path('category/<int:id>/', category, name='category'),
    path('contact/', contact, name='contact'),
    path('search/', search, name='search'),
    path('view/<int:id>/', view, name='view'),      
]