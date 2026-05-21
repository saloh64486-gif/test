from django.db import models

class Order(models.Model):
    # حقل لنص قصير يمثل اسم الطلب أو المنتج
    title = models.CharField(max_length=200)
    
    # حقل لنص طويل يمثل عنوان التوصيل
    address = models.TextField()
    
    # حقل منطقي يوضح هل تم التوصيل أم لا (افتراضياً لا False)
    is_delivered = models.BooleanField(default=False)

    # دالة لعرض اسم الطلب بشكل واضح في لوحة التحكم
    def __str__(self):
        return self.title