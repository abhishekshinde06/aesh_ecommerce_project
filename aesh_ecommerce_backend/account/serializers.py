from urllib import request
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    # NOTEE => we write this beacuse user can only enter the password they can't see the password
    password=serializers.CharField(write_only=True)
    # -------------------------------------------------
    class Meta:
        model = User
        fields = ['id', 'username','password', 'email','role','mobile_no']
    # if i will use User.objects.create so it only save password in plan text
    # but if i will User user.objects.create_user so it save password i  like a code in it means Hash the  password
   
    def create(self,validated_data):
        role = validated_data.pop('role')
       
        user = User.objects.create_user(
			validated_data['username'],
            validated_data.get('email',""),	
			validated_data['password'],
			
            # this vaildata data helo to get valid value of views to chekc and hash the passowrd
		)
        user.mobile_no = validated_data.get('mobile_no')
        user.role = role
     
        user.save()
       
        return user