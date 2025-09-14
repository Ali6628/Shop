from rest_framework import serializers
from main_app.models import Product, Customer, Order


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    customer_name = serializers.SerializerMethodField(read_only=True)
    products = serializers.SlugRelatedField(many=True, slug_field='id', queryset=Product.objects.all(), write_only=True)
    products_detail = ProductSerializer(source='products', many=True, read_only=True)
    total = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = Order
        fields = '__all__'
        extra_kwargs = {'customer': {'write_only': True}}

    def get_customer_name(self, obj):
        return Customer.objects.get(id=obj.customer.id).name

    def get_total(self, obj):
        ttl = sum(product.price for product in obj.products.all())
        if len(obj.products.all()) > 5:
            return ttl*(90/100)
        return ttl

    def validate_products(self, value):
        for product in value:
            if product.quantity == 0:
                raise serializers.ValidationError(f"Product {product.title} is not availabel!")
        return value

class CustomerSerializer(serializers.ModelSerializer):
    orders = OrderSerializer(many=True, read_only=True)
    class Meta:
        model = Customer
        fields = '__all__'