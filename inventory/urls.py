
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path(
        'export/',
        views.export_inventory,
        name='export_inventory'
    ),
]
