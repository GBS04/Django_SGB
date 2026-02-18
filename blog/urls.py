from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/crear/', views.crear_post, name='crear_post'),
    path('post/<int:pk>/', views.post_detalle, name='post_detalle'),
    path('autor/crear/', views.crear_autor, name='crear_autor'),
    path('categoria/crear/', views.crear_categoria, name='crear_categoria'),
]