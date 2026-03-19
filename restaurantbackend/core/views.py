from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Restaurant, Menu
from .serializers import RestaurantSerializer, MenuSerializer
from django.contrib.auth import authenticate


@api_view(['GET'])
def get_restaurants(request):
    restaurants = Restaurant.objects.all()
    serializer = RestaurantSerializer(restaurants, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_all_menu(request):
    menus = Menu.objects.all()
    serializer = MenuSerializer(menus, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is not None:
        return Response({"success": True, "message": "Login successful"})
    else:
        return Response({"success": False, "message": "Invalid credentials"})