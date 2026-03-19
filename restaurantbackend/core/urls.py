from django.urls import path
from .views import get_restaurants, get_all_menu
from .views import login_user

urlpatterns = [
    path('restaurants/', get_restaurants),
    path('menu/', get_all_menu),
    path('login/', login_user),
]