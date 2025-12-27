from django.urls import path
from blog.views import index, glasses, contact, best, shop, client, detail
urlpatterns = [
    path('',index,name='index'),
    path('glasses',glasses,name='glasses'),
    path('contact',contact,name='contact'),
    path('best',best,name='about'),
    path('shop',shop,name='shop'),
    path('detail/<int:id>/', detail, name='detail'),


]