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
		
class OrderItemSerializer(serializers.Serializer):
	from rest_framework import serializers

class BookedOrderSerializer(serializers.Serializer):
    product_name = serializers.CharField()
    product_image = serializers.CharField(allow_null=True)
    price = serializers.IntegerField()
    quantity = serializers.IntegerField()
    city = serializers.CharField()
    state = serializers.CharField()
    address = serializers.CharField()
    date=serializers.CharField()