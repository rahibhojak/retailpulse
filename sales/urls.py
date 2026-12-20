from django.urls import path
from . import views

urlpatterns = [
    path('', views.new_sale, name='new_sale'),
    path('history/', views.sale_history, name='sale_history'),
    path('analytics/', views.analytics_dashboard, name='analytics_dashboard'),
    path('export/', views.export_sales, name='export_sales'),
]