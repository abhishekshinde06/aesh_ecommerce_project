from django.urls import path
from account import views

urlpatterns = [
	path('seller/',views.SellerRegisterView.as_view()),
	path('customer/',views.CustomerRegisterView.as_view()),
	path('userinfoupdate/',views.UserEditProfile.as_view()),
	path('userinfo/',views.UserProfileView.as_view())
	
]



