from rest_framework import status , permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order,OrderItem
from .serializers import OrderSerializer
from cart.models import Cart,CartItem

class CreateOrderView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request):
        try :
            cart = Cart.objectd.get(user=request.user)
        except Cart.DoesNotExist:
            return Response({'error':'empty cart'} , status=status.HTTP_404_NOT_FOUND)

        if not cart.items.exists():
            return Response({'error':'empty cart'} , status=status.HTTP_404_NOT_FOUND)
        order = Order.objects.create(user=request.user)

        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )
        order.calculate_total()
        cart.items.all().delete()
        serializer = OrderSerializer(order)
        return Response(serializer.data)

class OrderListView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        def get(self, request):
            orders = Order.objects.filter(user=request.user).order_by('-created_at')
            serializer = OrderSerializer(orders, many=True)
            return Response(serializer.data)