from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio),
    path('crear/', views.crear_post),
    path('buscar/', views.buscar),
    path('resultados/', views.resultados),
]