from pyexpat import model
from account.models import User
from orders.models import  Createorder, OrderItem, UserProductCart
User
from rest_framework import serializers


class ProductcartSerializer(serializers.ModelSerializer):
	product_name= serializers.CharField(source="Product.product_name",read_only=True)
	product_image = serializers.SerializerMethodField()
	product_total_price = serializers.SerializerMethodField() 
	 
	'''This field call a funtion for data that we mention of the field name def get_product_image'''

	class Meta:
		model = UserProductCart 
		fields = "__all__"
		extra_kwargs = {
            'customer': {'required': False}
        }
	def get_product_image(self,obj):
		image= obj.Product.images.first()
		if image:
			return image.Image_url
		else:
			return None
		
	def get_product_total_price(self,obj):
		product_quantity=int(obj.product_quantity)
		return obj.Product.product_sellingprice*product_quantity



class OrderCreateSerializer(serializers.ModelSerializer):
	class Meta:
		model=Createorder
		fields="__all__"
		
class OrderItemSerializer(serializers.ModelSerializer):
	date=serializers.SerializerMethodField()
	product_name = serializers.SerializerMethodField()
	state = serializers.SerializerMethodField()
	city = serializers.SerializerMethodField()
	address = serializers.SerializerMethodField()
	Image_url= serializers.SerializerMethodField()
	customer_name = serializers.SerializerMethodField()
	class Meta:
		model=OrderItem
		fields = "__all__"
	def get_product_name(self,obj):
		return obj.product.product_name
	def get_state(self,obj):
		return obj.User_address.state 
	def get_city(self,obj):
		return obj.User_address.city
	def get_address(self,obj):
		return obj.User_address.address
	def get_date(self,obj):
		return obj.User_address.created_at.strftime("%d-%m-%Y")
	def get_Image_url(self,obj):
		return obj.product.images.first().Image_url
	def get_customer_name(self,obj):
		return obj.User_address.customer.username
class BookedOrderSerializer(serializers.Serializer):
    product_name = serializers.CharField()
    product_image = serializers.CharField(allow_null=True)
    price = serializers.IntegerField()
    quantity = serializers.IntegerField()
    city = serializers.CharField()
    state = serializers.CharField()
    address = serializers.CharField()
    date=serializers.CharField()
	