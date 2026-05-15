
from functools import partial
import http
from account.models import User
from account.serializers import UserSerializer

from rest_framework.generics import RetrieveAPIView,ListCreateAPIView
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.views import APIView
from rest_framework import status

from rest_framework.response import Response
# Genrics Create api only use to create data it means post
class SellerRegisterView(ListCreateAPIView):
	serializer_class=UserSerializer
	permission_classes = [AllowAny]
	# ---------------------------------------------------------------------------
	# IMPORTANT  : This perform help us to change any field value forcefully 
	# ====================================
	def perform_create(self, serializer):
		serializer.save(role='seller') 

class CustomerRegisterView(APIView):
	permission_classes = [AllowAny]
	def get(self,request):
		customer_data = User.objects.filter(role="Customer")
		serializer=UserSerializer(customer_data,many=True)
		return Response(serializer.data,status=status.HTTP_200_OK)
	def post(self,request):
		serializer = UserSerializer(data=request.data)
		if serializer.is_valid():
			serializer.save(role='customer')
			return Response(serializer.data,status=status.HTTP_200_OK)
		return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
	
class UserProfileView(RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user
# def loign
# To Check User login we used JWT token and it's api we mentioned in main app uri whenever User enter the password and email so after this user call Jwt toen api is it's ok user can go inside the app.

class UserEditProfile(APIView):
	permission_classes = [IsAuthenticated]
	def patch(self,request):
		user=User.objects.get(username=request.user)
		
		serializer=UserSerializer(user,data=request.data,partial=True)
		
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data,status=200)
		return Response(serializer.errors,status=400)
