from itertools import product

from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Cart ,CartItem
from .serializers import CartSerializer , CartItemSerializer
from catalog.models import Product

class CartView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        cart,_ = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)



    def post(self, request):
        cart,_ = Cart.objects.get_or_create(user=request.user)
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity'))

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response( {'error' : 'Not Found'} , status=status.HTTP_404_NOT_FOUND)

        item , created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            item.quantity += quantity
        item.save()

        serializer = CartItemSerializer(item)
        return Response(serializer.data, status=status.HTTP_201_CREATED)



    def delete(self, request):
        cart,_ = Cart.objects.get_or_create(user=request.user)
        product_id = request.data.get('product_id')

        try:
            item = Cart.objects.get(cart=cart,product_id=product_id)
            item.delete()
            return Response({'message' : 'Item deleted'}, status=status.HTTP_204_NO_CONTENT)
        except Cart.DoesNotExist:
            return Response( {'error' : 'Not Found'} , status=status.HTTP_404_NOT_FOUND)

