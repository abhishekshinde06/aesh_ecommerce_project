from dataclasses import field
from itertools import product
from productapp.models import Addproducts, BannerImage, ProductImage
from rest_framework import serializers

class ProductImageserializer(serializers.ModelSerializer):
	class Meta:
		model = ProductImage
		fields = ["Image_url"]

class Addproductserializer(serializers.ModelSerializer):
	images=ProductImageserializer(many=True,read_only=True)
	
	class Meta:
		model = Addproducts
		fields='__all__'

class BannerSerializer(serializers.ModelSerializer):
	class Meta:
		model= BannerImage
		fields = '__all__'