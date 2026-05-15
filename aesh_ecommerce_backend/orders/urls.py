from django import views
from django.urls import path
from orders import views
urlpatterns = [
	path("cart/",views.ProductCart.as_view()),
	path("cart/<int:pk>/",views.ProductCartOperations.as_view()),
	path("cartfinalprice/",views.ProductCartFinal.as_view()),
	path("createorder/",views.CreateOrder.as_view()),
	path('payment/',views.CreatePayment.as_view()),
	path('verify-payment/',views.VerifyPayment.as_view()),
	path("sellersee/",views.OrderItemSellerSee.as_view()),
	path("bookedorder/",views.BookedOrderItem.as_view())
]

