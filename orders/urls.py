from django.urls import path
from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from . import views

urlpatterns = [
    # 1. روابط العمليات الأساسية (Class-Based Views) 
    path('list/', views.OrderListView.as_view(), name='order_list'),
    path('add/', views.OrderCreateView.as_view(), name='order_add'),
    path('update/<int:pk>/', views.OrderUpdateView.as_view(), name='order_update'),
    path('delete/<int:pk>/', views.OrderDeleteView.as_view(), name='order_delete'),
    
    # 2. دوال اللوج الجاهزة وصفحة إنشاء حساب جديد المدمجة
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', CreateView.as_view(
        template_name='registration/register.html',
        form_class=UserCreationForm,
        success_url='/orders/login/'
    ), name='register'),

    # 3. رابط الـ API الخاص بجدول الدليفري لإرجاع صيغة JSON
    path('api/orders/', views.OrderListCreateAPI.as_view(), name='api_order_list'),
]

# urlpatterns = [
#     path('', views.order_list, name='order_list'),
#     path('add/', views.order_add, name='order_add'),
#     path('update/<int:order_id>/', views.order_update, name='order_update'), 
#     path('delete/<int:order_id>/', views.order_delete, name='order_delete'), 
# ]