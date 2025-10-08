from django.shortcuts import render
from .models import MainPage, Menu, Contact



# Create your views here.
def base(request):
    main = MainPage.objects.get()
    items = Menu.objects.all()
    cont = Contact.objects.get()
    user = request.user
    context = {
        'main': main,
        'items': items,
        'cont': cont,
        'user': user
        }
    return render(request, 'home/index.html', context)

def menu (request):
    items = Menu.objects.all()
    context = {'items': items}
    return render(request, 'home/menu.html', context)

def contact (request):
    cont = Contact.objects.get()
    context = {'cont': cont}
    return render(request, 'home/contact.html', context)
