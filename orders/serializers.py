from rest_framework import serializers
from .models import Order

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        # تحديد الحقول الحرفية التي سيتم تحويلها إلى JSON لتطبيق الموبايل
        fields = ['id', 'title', 'address', 'is_delivered']