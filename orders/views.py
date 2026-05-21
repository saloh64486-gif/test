from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin  
from rest_framework.generics import ListCreateAPIView      
from .models import Order
from .serializers import OrderSerializer

#___________________________________________________________________________________________
#___________________________________________________________________________________________

# # 1. دالة عرض جميع طلبات التوصيل (List)
# def order_list(request):
#     # جلب جميع الطلبات من قاعدة البيانات
#     orders = Order.objects.all()
#     # إرسال البيانات إلى صفحة الـ HTML عبر الكونتيكست
#     return render(request, 'orders/order_list.html', {'orders': orders})


# # 2. دالة إضافة طلب توصيل جديد (Add)
# def order_add(request):
#     # إذا قام المستخدم بضغط زر الإرسال (POST)
#     if request.method == 'POST':
#         title = request.POST.get('title')
#         address = request.POST.get('address')
        
#         # إنشاء الطلب وحفظه في قاعدة البيانات
#         Order.objects.create(title=title, address=address)
#         # بعد الحفظ، قم بتحويل المستخدم إلى صفحة عرض الطلبات
#         return redirect('order_list')
        
#     # إذا كان المستخدم يستعرض الصفحة فقط (GET)، اعرض له الفورم فارغ
#     return render(request, 'orders/order_form.html')

# # 3. دالة تعديل الطلب (Update) - تستقبل معرّف الطلب order_id
# def order_update(request, order_id):
#     # جلب الطلب بناءً على الـ ID الخاص به
#     order = Order.objects.get(id=order_id)
    
#     if request.method == 'POST':
#         order.title = request.POST.get('title')
#         order.address = request.POST.get('address')
#         # تحديث حالة التوصيل بناءً على ما إذا تم اختيارها في الفورم أم لا
#         order.is_delivered = 'is_delivered' in request.POST
#         order.save() # حفظ التعديلات في قاعدة البيانات
#         return redirect('order_list')
        
#     return render(request, 'orders/order_form.html', {'order': order})


# # 4. دالة حذف الطلب (Delete) - تستقبل معرّف الطلب order_id
# def order_delete(request, order_id):
#     order = Order.objects.get(id=order_id)
#     if request.method == 'POST':
#         order.delete() # حذف الطلب نهائياً
#         return redirect('order_list')
        
#     return render(request, 'orders/order_confirm_delete.html', {'order': order})

#___________________________________________________________________________________________
#___________________________________________________________________________________________


from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin  
from rest_framework.generics import ListCreateAPIView      
from .models import Order
from .serializers import OrderSerializer


# 1. كلاس عرض قائمة طلبات المنتجات (يسمح فقط للمسجلين بالوصول ورؤية المحتوى)
class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'
    login_url = 'login'  # إعادة التوجيه لصفحة تسجيل الدخول إذا حاول زائر غير مسجل الدخول


# 2. كلاس إضافة طلب جديد (محمي - متاح للكل بعد تسجيل الدخول)
class OrderCreateView(LoginRequiredMixin, CreateView):
    model = Order
    fields = ['title', 'address']
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('order_list')
    login_url = 'login'


# 3. كلاس تعديل طلب (تأمين صارم: مخصص للـ Superuser أو الإدارة)
class OrderUpdateView(LoginRequiredMixin, UpdateView):
    model = Order
    fields = ['title', 'address', 'is_delivered']
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('order_list')
    login_url = 'login'


# 4. كلاس حذف طلب (تأمين صارم: مخصص للـ Superuser أو الإدارة)
class OrderDeleteView(LoginRequiredMixin, DeleteView):
    model = Order
    template_name = 'orders/order_confirm_delete.html'
    success_url = reverse_lazy('order_list')
    login_url = 'login'


# كلاس الـ API الخاص بجدول الدليفري لإرجاع JSON 
class OrderListCreateAPI(ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer