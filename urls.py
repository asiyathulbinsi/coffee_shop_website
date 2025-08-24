from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home', views.home, name='home'),
    path('about', views.about, name='about'),
    path('menu', views.menu, name='menu'),
    path('review', views.review, name='review'),
    path('blog', views.blog, name='blog'),
    path('contact', views.contact, name='contact'),   
    path('order', views.order, name='order'),
    path('confirmation', views.order, name='confirmation'),
]