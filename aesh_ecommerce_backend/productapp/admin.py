from django.contrib import admin
from productapp.models import Addproducts, BannerImage,ProductImage, UserProfile

# Register your models here.
admin.site.register(Addproducts)
admin.site.register(ProductImage)
admin.site.register(UserProfile)
admin.site.register(BannerImage)
