
from django.shortcuts import render
from .models import MenuItem, Staff


def home(request):
    return render(request, 'restaurant/home.html')


def menu(request):
    items = MenuItem.objects.filter(is_available=True)
    return render(request, 'restaurant/menu.html', {'items': items})


def administration(request):
    staff = Staff.objects.all()
    return render(request, 'restaurant/administration.html', {'staff': staff})


def contact(request):
    return render(request, 'restaurant/contact.html')
