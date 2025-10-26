import random
import uuid
from django.utils import timezone
from rest_framework import status , permissions
from rest_framework.status import is_success
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Payment
from orders.models import Order
from .serializers import PaymentSerializer


class StartPaymentView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    def post (self, request):
        order_id = request.data.get('order_id')

        try :
            order = Order.objects.get(id=order_id , user=request.user)
        except Order.DoesNotExist:
            return Response({'error': 'Order does not exist'}, status=status.HTTP_404_NOT_FOUND)

        if hasattr(order, 'payment'):
            return Response({'error': 'Payment already started'}, status=status.HTTP_400_BAD_REQUEST)
        fake_authority = str(uuid.uuid4())

        payment = Payment.objects.create(
            order = order,
            amount = order.amount,
            status = order.status,
            authority = fake_authority,
            created_at = timezone.now()
        )
        fake_authority_url = f"https://fake-gateway.com/start/{fake_authority}"

        return Response({
            'message': 'Payment created',
            'payment_url': fake_authority_url,
            'authority': fake_authority,
        },status=status.HTTP_201_CREATED
        )

class VerifyPaymentView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post (self, request):
        authority = request.data.get('authority')

        try :
            payment = Payment.objects.get(authority=authority, user=request.user)
        except Payment.DoesNotExist:
            return Response({'error': 'Payment does not exist'}, status=status.HTTP_404_NOT_FOUND)

        is_success = random.choice([True, False])

        if is_success:
            payment.status = 'success'
            payment.ref_id = str(uuid.uuid4())[:10]
            payment.order.status = 'paid'
            payment.order.save()
            payment.save()
            return Response({
                'message': 'پرداخت با موفقیت انجام شد.',
                'ref_id': payment.ref_id
            }, status=status.HTTP_200_OK)
        else:
            payment.status = 'failed'
            payment.save()
            return Response({'message': 'پرداخت ناموفق بود.'}, status=status.HTTP_400_BAD_REQUEST)

'''
from zarin pal : MERCHANT_ID, callback_url, authority, ref_id 
from pay.ir : API_KEY, redirect_url, token, transId
from Stripe : secret_key, session_id, payment_intent

'''