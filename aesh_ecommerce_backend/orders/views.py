
from django.http import Http404
from django.shortcuts import redirect
from account.models import User
from rest_framework.filters import SearchFilter
from orders.models import Createorder, OrderItem, Razorpay, UserProductCart
from orders.serializers import BookedOrderSerializer, OrderCreateSerializer, OrderItemSerializer, ProductcartSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.conf import settings
from rest_framework.permissions import IsAuthenticated
import razorpay
# Create your views here.

class ProductCart(APIView):
	permission_classes=[IsAuthenticated]
	'''I Made this to check each user every data in get and alos when someone click adddotcart button on productdeatil page so it call post and enter in the single user that we have give'''
	def get(self,request):
		product_cart_data = UserProductCart.objects.filter(customer=request.user)
		serializer=ProductcartSerializer(product_cart_data,many=True)
		return Response(serializer.data,status=status.HTTP_200_OK)
	
	def post(self,request):
		serializer=ProductcartSerializer(data=request.data)
		print("this is the user informaitom =====?>?>",request.user)
		if serializer.is_valid():
			
			serializer.save(customer=request.user)
			return Response(serializer.data,status=status.HTTP_201_CREATED)
		return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
	
class ProductCartOperations(APIView):
	permission_classes=[IsAuthenticated]
	def get_object(self,pk):
		try:
			return UserProductCart.objects.get(pk=pk)
		except UserProductCart.DoesNotExist:
			raise Http404
	def delete(self,request,pk):
		product_cart_data=self.get_object(pk)
		product_cart_data.delete()
		return Response( {"message": "Cart item deleted successfully"},status=status.HTTP_204_NO_CONTENT)
	# ===================================================================
# this is jas been made to product final price it call by fronted where fronted send it a id of product and whenever user add a product it call using the user id it calculate final price
class ProductCartFinal(APIView):
	permission_classes = [IsAuthenticated]
	def get(self,request):	
		UserCartData = UserProductCart.objects.filter(customer=request.user)
		
	
		if UserCartData:
			final_price=0
			for cartitem in UserCartData:
				final_price +=int(cartitem.Product.product_sellingprice)*int(cartitem.product_quantity)
	
			return Response({"final_price":final_price},status=200)
		return Response({"message":"User don.t have any product in cart"},status=400)


'''This help to logged in user. it made only one create order not many accoring two the cart only make one'''
class CreateOrder(APIView):
	permission_classes = [IsAuthenticated]
	def get(self,request):
		
		all_user_data = Createorder.objects.all()
		serializer = OrderCreateSerializer(all_user_data,many=True)
		return Response(serializer.data,status=200)
	def post(self,request):
		cartdata = UserProductCart.objects.filter(customer=request.user)
		if cartdata:
			final_price=0
			product_market_price=0
			# this help only calcutlate the final price that's it
			for cart_item in cartdata:
				product_market_price+= cart_item.Product.product_marketprice*int(cart_item.product_quantity)
				final_price+= cart_item.Product.product_sellingprice*int(cart_item.product_quantity)
			total_discount = product_market_price-final_price
			print("total discount ammount",total_discount)
			print("total_maketprice",product_market_price)
			serializer=OrderCreateSerializer(data=request.data)
			if serializer.is_valid():
				serializer.save(
					total_amount=final_price,
					customer = request.user,
					total_discount=total_discount,
					total_market_price = product_market_price
				)
				return Response(serializer.data,status=201)
			return Response(serializer.errors,status=404)
		return Response({"message":"user don't have anything inside the cart"},status=400)
	
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

class CreatePayment(APIView):
	permission_classes = [IsAuthenticated]
	def post(self,request):
		order = Createorder.objects.get(id=request.data["order_id"])
		   # Razorpay order create
		try:
			# It help to make the razorpay order id to send into the models
			razorpay_order = client.order.create({
				"amount": order.total_amount * 100,  # rupees to paise
				"currency": "INR",
				"receipt": f"order_{order.id}"
			})

			payment = Razorpay.objects.create(
				order=order,
				razorpay_order_id=razorpay_order["id"],
				amount=order.total_amount,
				status="PENDING"
			)
			
			return Response({
				"razorpay_order_id": razorpay_order["id"],
				"amount": order.total_amount,
				"currency": "INR",
				"order_id": order.id
			})
		
		except Exception as e:
			print("this is the error",e)	
		return Response({"message":"something in wrong"},status=400)
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
class VerifyPayment(APIView):
	def post(self,request):
	
		try:
			
			print("DATA:", request.data)
			razorpay_order_id= request.data["razorpay_order_id"]
			razorpay_payment_id= request.data["razorpay_payment_id"]
			razorpay_signature=request.data["razorpay_signature"]
			create_order_id = request.data["order_id"]
			# when payment has been done so  razopay send some data as a response to fronted and frotned call this api and send data to this to verfiy the signature
			client.utility.verify_payment_signature({
						"razorpay_order_id":razorpay_order_id,
						"razorpay_payment_id":razorpay_payment_id,
						"razorpay_signature":razorpay_signature
					})
			# when signature is verfied so it just added payment id in create order empty field and change payment satatus pending to paid
			User_order = Createorder.objects.get(id=create_order_id)
			User_order.payment_status="Paid"
			User_order.razorpay_order_id=razorpay_order_id
			User_order.razorpay_payment_id=razorpay_payment_id
			User_order.razorpay_signature=razorpay_signature
			User_order.save()
			return Response({"message":"Payment  Verified Successfully"},status=200)
		except Exception as e:
			print("This catch the error of verify payment",e)
			return Response({"message":"Paymenat Verification Failed"},status=400)

# This help to filter order item data according to each SELLER

class OrderItemSellerSee(APIView):
	
	def get(self,request):
		order_data=OrderItem.objects.filter(seller=request.user)
		serializer=OrderItemSerializer(order_data,many=True)
		return Response(serializer.data,status=200)
	def post(self,request):
			cart_data = UserProductCart.objects.filter(customer=request.user)
			if cart_data:
				try:
					print("this is the cart data",cart_data)
					print(request.data["order_id"])
					order_address = Createorder.objects.get(id=request.data["order_id"])
					print("this is data",order_address)
					for cart_items in cart_data:
						OrderItem.objects.create(
							User_address=order_address,
							product=cart_items.Product,
							seller=cart_items.Product.seller_id,
							size=cart_items.product_size,
							colour=cart_items.product_colour,
							quantity=cart_items.product_quantity,
							price=int(cart_items.product_quantity)*cart_items.Product.product_sellingprice
						)
					cart_data.delete()
					return Response({"message": "Order User views"},status=201)
				except Exception as e:
					print("this is the error in seller see",e)	
			else:
				print("user don't have anything inside the cart")
		
				return Response({"message":"seller error"},status=400)
class BookedOrderItem(APIView):
	permission_classes = [IsAuthenticated]
	search_fields = ["product__product_name","price"]
	def get(self,request):
		"""This is what actually Customer see aftre the order"""
		# User come by the request to filter specific user data i used customer foregin key that come into the creatorder
		items = OrderItem.objects.filter(User_address__customer=request.user).select_related("product", "User_address").prefetch_related("product__images")
		items=SearchFilter().filter_queryset(request,items,self)
		data_list = []
		for item in items:
			first_image=item.product.images.first()
			print("this is the data",item.User_address.created_at.date())
			data_list.append({
			"product_image": first_image.Image_url,
			"product_name": item.product.product_name,
			"address":item.User_address.address,
			"city":item.User_address.city,
			"state":item.User_address.state,
			"quantity":item.quantity,
			"price":item.price,
			"date":item.User_address.created_at.strftime("%d-%m-%Y")

			}
			)
			
		
			serializer = BookedOrderSerializer(data_list,many=True)
		return Response(serializer.data,status=200)
