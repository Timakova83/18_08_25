from django.urls import path
from .views import *

urlpatterns = [
    path('', PageHome.as_view(), name='urlHome'),
    path('search', SearchProduct.as_view(), name='urlSearch')
    #http://127.0.0.1:8000/search?q=ноутбук
]