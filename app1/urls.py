from django.urls import path
from .views import index, category, contact, search, view



urlpatterns = [
    path('', index, name='home'),
    path('category/<slug:slug>/', category, name='category'),
    path('contact/', contact, name='contact'),
    path('search/', search, name='search'),
    path('view/<int:pk>/', view, name='view'),
]