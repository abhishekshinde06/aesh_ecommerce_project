from operator import mod
from statistics import mode
from tkinter import CASCADE
from django.db import models

from account.models import User
from productapp.models import Addproducts

# Create your models here.
class Productorder(models.Model):
	user =models.ForeignKey(User,on_delete=models.CASCADE)
	created_at=models.DateTimeField(auto_now_add=True)
	total_ammount=models.DecimalField( max_digits=5, decimal_places=2)

# 🔥 This is Prouct Table Cart There i have included many 🔥funtality 🔥
'''first we use customer id ➜ to check which customer's producct inside the cart for this i user user forgin key'''
# 2. AddPodcut as a forgein key we use beause we dont want to save again product data that's why we made this when we send prduct id so its automaticlly fetch imp data using serilizer.✔ 
class UserProductCart(models.Model):
	customer=models.ForeignKey(User,related_name="User_info",on_delete=models.CASCADE)
	Product = models.ForeignKey(Addproducts,related_name="Product",on_delete=models.CASCADE)
	product_size = models.CharField(max_length=10)
	# i have not made any field there for product total price
	product_colour = models.CharField(max_length=20)
	product_quantity = models.CharField(max_length=10)
'''When we Click for Pay so the open it take user info like address,city...etc and saved in Create Table using custoemr id'''
class Createorder(models.Model):
	customer = models.ForeignKey(User,related_name="User_address",on_delete=models.CASCADE,blank=True,null=True)
	total_discount=models.IntegerField(null=True,blank=True)
	address=models.TextField(max_length=300)
	total_market_price=models.IntegerField(null=True,blank=True)
	city = models.CharField(max_length=50)
	state= models.CharField(max_length=100)
	total_amount =models.IntegerField(null=True,blank=True)
	pincode=models.IntegerField()
	payment_status = models.CharField(max_length=50, default="Pending")
	razorpay_order_id = models.CharField(max_length=255, blank=True, null=True) #It means bill no when i create order that time it has been crated 
	razorpay_payment_id = models.CharField(max_length=255, blank=True, null=True)# it's paymet id not order create id. it create after the payment
	razorpay_signature = models.CharField(max_length=255, blank=True, null=True)
	created_at=models.DateTimeField(auto_now_add=True)

class Razorpay(models.Model):
	order = models.ForeignKey(Createorder,related_name="order",on_delete=models.CASCADE)
	razorpay_order_id = models.CharField(max_length=100)
	amount = models.IntegerField()  # in rupees
	Payment_status=[
            ("PENDING", "PENDING"),
            ("SUCCESS", "SUCCESS"),
            ("FAILED", "FAILED"),	
        ]
	status=models.CharField(max_length=20,choices=Payment_status,default="PENDING")
	created_at = models.DateTimeField(auto_now_add=True)

'''Now when you proceed so user card data we itelete one by one by and addingsome detail like seller and adding user address in each item of cart'''
class OrderItem(models.Model):

	User_address = models.ForeignKey(Createorder,related_name="User_address",on_delete=models.CASCADE,null=True,blank=True)
	product=models.ForeignKey(Addproducts,on_delete=models.CASCADE)
	seller = models.ForeignKey(User,related_name="seller",on_delete=models.CASCADE,null=True)
	quantity = models.IntegerField()
	price = models.IntegerField()
	size = models.CharField(max_length=20)
	colour = models.CharField(max_length=50)
