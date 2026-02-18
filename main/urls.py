from django.urls import path
from . import views

urlpatterns = [
    path('',views.index, name='index'),
    path('menu.html/', views.menu, name='menu'),
    path('about.html/',views.about, name='about'),
    path('book.html/',views.book, name='book'),
]
