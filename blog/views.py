from django.shortcuts import render
from .models import Sungla, Best, Contact, Glasses, Shop, Client
# Create your views here.
def index(request):
    title='home'
    sungla=Sungla.objects.all()
    best= Best.objects.all()
    contact=Contact.objects.all()
    glasses=Glasses.objects.all()
    shop=Shop.objects.all()
    client=Client.objects.all()
    malumotlar={
        'title':title,
        'best':best,
        'sungla':sungla,
        'contact':contact,
        'glasses':glasses,
        'shop':shop,
        'client':client,
    }
    return render(request,'index.html', context=title)
def best(request):
    title='about'
    best = Best.objects.all()
    malumotlar={
        'title':title,
        'best':best,
    }
def detail(request, id):
    title='detail'
    best = Best.objects.get(id=id)
    return render(request,'about.html', context={'title':title,'b':best})
def contact(request):
    title='contact'
    contact=Contact.objcts.all()
    malumotlar={
        'title':title,
        'contact':contact,
    }
def detail(request, id):
    title='detail'
    contact=Contact.objects.get(id=id)
    return render(request,'contact.html', context={'title':title,'k':contact})
def glasses(request):
    title='glasses'
    glasses=Glasses.objects.all()
    malumotlar={
        'title':title,
        'glasses':glasses,
        }
def detail(request, id):
    title='detail'
    glasses= Glasses.objects.get(id=id)
    return render(request,'glasses.html', context={'title':title,'g':glasses})
def shop(request):
    title='shop'
    shop=Shop.objects.all()
    maluymotlar={
        'title':title,
        'shop':shop,
    }
def detail(request, id):
    title=detail,
    shop= Shop.objects.get(id=id)
    return render(request,'shop.html', context={'title':title, 's':shop})
def client(request):
    title='client'
    client=Client.objects.all()
    malumotlar={
        'title':title,
        'client':client,
    }

    def detail(request, id):
        title = detail,
        client = Client.objects.get(id=id)
    return render (request,'client.html', context={'title':title,'c':client})