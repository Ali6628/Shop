from .models import *
from .serializers import *
from  rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.utils.timezone import now
from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone
from .pagination import FivePagination

class OrderDone(APIView):
    def post(self, request, order_id):

        order = Order.objects.get(id=order_id)
        order.state = "done"
        order.created = timezone.now()
        order.save() 

        for product in order.products.all():
            product.quantity -= 1
            product.sells += 1
            product.save()

        return Response({"message": "Order is done"})

class ProductList(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['price', 'quantity']
    ordering_fields = ['price', 'quantity', 'title', 'sells']
    ordering = ['sells']
    pagination_class = FivePagination
    

class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class CustomerList(generics.ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class CustomerDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class OrderList(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class OrderListFilter(generics.ListAPIView):
    def get_queryset(self):
        customer_id = self.kwargs['pk']
        return Order.objects.filter(customer=customer_id)
    serializer_class = OrderSerializer

class OrderDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class OrderCreate(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class TodayOrders(generics.ListAPIView):
    serializer_class = OrderSerializer
    def get_queryset(self):
        today = now().date()
        return Order.objects.filter(created__date=today).filter(state='done')

class ProductRare(generics.ListAPIView):
    queryset = Product.objects.filter(quantity__lt=5)
    serializer_class = ProductSerializer

