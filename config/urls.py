from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

from inventory import views as inventory_views


urlpatterns = [
    # Administration
    path('admin/', admin.site.urls),

    # Authentication
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    # Applications
    path('', include('inventory.urls')),
    path('sales/', include('sales.urls')),

    # Stock alerts
    path(
        'stock-alerts/',
        inventory_views.stock_alerts,
        name='stock_alerts'
    ),
]