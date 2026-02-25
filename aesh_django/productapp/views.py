
from django.http import Http404
from productapp.models import Addproducts, ProductImage
from productapp.serializers import Addproductserializer, ProductImageserializer
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


# Create your views here.
class Addproduct(APIView):
    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        return [IsAuthenticated()]

    def get(self, request):
        products = Addproducts.objects.all()
        serializer = Addproductserializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = Addproductserializer(data=request.data)

        if serializer.is_valid():
            product = serializer.save()

            images = request.data.getlist('images')

            for img in images:
                ProductImage.objects.create(
                    Product_info=product,
                    Image_url=img
                )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class Productopertion(APIView):
	permission_classes=[IsAuthenticated]
	def get_object(self,pk):
		try:
			return Addproducts.objects.get(pk=pk)
		except Addproducts.DoesNotExist:
			raise Http404
	def get(self,request,pk):
		productdata=self.get_object(pk)
		serializer=Addproductserializer(productdata)
		return Response(serializer.data,status=status.HTTP_200_OK)

	def put(self,request,pk):
		productdata=self.get_object(pk)
		serializer=Addproductserializer(productdata,data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data,status=status.HTTP_200_OK)
		else:
			return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
	def delete(self,request,pk):
		productdata=self.get_object(pk)
		productdata.delete()
		data=Addproducts.objects.all()
		serializer=Addproductserializer(data,many=True)
		return Response(serializer.data,status=status.HTTP_200_OK)

# This image set only help to get all images that's it and we all not doing anythin to add iamge using this /
class Imageset(APIView):

	def get(self,request):
		img_data= ProductImage.objects.all()
		serializer=ProductImageserializer(img_data,many=True)
		return Response(serializer.data,status=status.HTTP_200_OK)
'''====++++===================================++++++++++++++=========='''
# I have made this beacuse when  i need to delete specific product images so i can do this using THis. i give it id in rul in check id and deleter the image
class Productimgoperation(APIView):
	permission_classes = [IsAuthenticated]
	def get_object(self,pk):
		try:
			return ProductImage.objects.filter(Product_info=pk)
		except ProductImage.DoesNotExist:
			raise Http404
	def delete(self,request,pk):
		data=self.get_object(pk)
		print(data)
		data.delete()
		img_data=ProductImage.objects.all()
		serializer=ProductImageserializer(img_data,many=True)
		return Response(serializer.data,status=status.HTTP_200_OK)
		
