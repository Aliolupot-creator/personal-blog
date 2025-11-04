# mypersonalblog/blog/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name='blog_list'), # Corresponds to /
    path('blog/', views.blog_list, name='blog_list_alt'), # Corresponds to /blog
    path('show_all/', views.show_all, name='show_all'), # Corresponds to /show_all
    path('about/', views.about, name='about'), # Corresponds to /about
]