from django.shortcuts import render
from .models import home

def index(request):
    return render(request, 'index.html')
def homes(request):
    return render(request, 'home.html')
def about(request):
    return render(request, 'about.html')
def menu(request):
    items = home.objects.all()
    return render(request, 'menu.html', {'items': items})
def review(request):
    return render(request, 'review.html')
def contact(request):
    return render(request, 'contact.html')
def blog(request):
    return render(request, 'blog.html')
def order(request):
    return render(request, 'order.html')
def confirmation(request):
    return render(request, 'confirmation.html')