from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/',views.add_Product, name='add'),
    path('edit/<int:id>/',views.edit_Product, name='edit'),
    path('delete/<int:id>/',views.delete_Product, name='delete')
]