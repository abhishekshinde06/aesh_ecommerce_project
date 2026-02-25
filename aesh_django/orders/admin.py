from django.contrib import admin
from orders.models import Createorder, OrderItem, Razorpay, UserProductCart

# Register your models here.
admin.site.register(UserProductCart)
admin.site.register(OrderItem)
admin.site.register(Createorder)
admin.site.register(Razorpay)