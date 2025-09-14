from django.urls import path
from . import views
urlpatterns = [
    path('products/', views.ProductList.as_view()),
    path('products/rares/', views.ProductRare.as_view()),
    path('products/<pk>/', views.ProductDetail.as_view()),
    path('customers/', views.CustomerList.as_view()),
    path('customers/<pk>/', views.CustomerDetail.as_view()),
    path('orders/', views.OrderList.as_view()),
    path('orders/create/', views.OrderCreate.as_view()),
    path('orders/today/', views.TodayOrders.as_view()),
    path('orders/<pk>/', views.OrderDetail.as_view()),
    path('customer/<pk>/orders/', views.OrderListFilter.as_view()),
    path('orders/<int:order_id>/done/', views.OrderDone.as_view()),
]
