
from django.urls import path
from backend.views import index_page

urlpatterns = [
    path('index',index_page,name='index')
    
]