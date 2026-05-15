from django.urls import path
from productapp import views

urlpatterns = [
	path('addproduct/',views.Addproduct.as_view()),
	path('addproduct/<int:pk>/',views.Productopertion.as_view()),
	path('productimg/',views.Imageset.as_view()),
	path('productimg/<int:pk>/',views.Productimgoperation.as_view()),
	path('productlist/',views.ProductList.as_view()),
	path('banner/',views.BannerImageAPIView	.as_view())

]
