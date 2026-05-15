
from email.policy import default
from itertools import product
from math import prod
from django.db import models
from django.urls import include
from account.models import User

# Create your models here.

class UserProfile(models.Model):
	user = models.OneToOneField(User,on_delete=models.CASCADE)
	def __str__(self):
		return self.user.username
class Addproducts(models.Model):
	CATEGORY_CHOICES =(
	('electric',"Electric"),
	('jewelery',"Jewelery"),
	('fashion',"Fashion")
	)
	product_category=models.CharField(max_length=20,choices=CATEGORY_CHOICES)
	product_name=models.CharField( max_length=50)
	product_brand=models.CharField(max_length=20)
	product_description=models.CharField(max_length=800)
	product_colour=models.JSONField(default=list)
	product_size=models.JSONField(default=list)
	product_quantity=models.CharField(max_length=10)
	product_marketprice=models.IntegerField()
	product_discount=models.IntegerField()
	gender = models.CharField(max_length=50,null=True,blank=True)
	product_sellingprice=models.IntegerField()
	seller_id = models.ForeignKey(
		User,
		related_name="User_information",
		on_delete=models.CASCADE,
		null=True,
		blank=True
	)
	

class ProductImage(models.Model):
	Img_id=models.AutoField(primary_key=True)
	Image_url = models.URLField()
	Product_info=models.ForeignKey(
		Addproducts,
		related_name="images",
		on_delete=models.CASCADE
	)

class BannerImage(models.Model):
	title = models.CharField(max_length=50)
	Banner=models.ImageField(upload_to="banners/")
	active=models.BooleanField(default=True)
	def __str__(self):
		return self.title