from django.contrib import admin

# Register your models here.
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'reg_no', 'product_description', 'username', 'room_no',
        'model_no', 'product_sr_no', 'make', 'date_of_purchasing',
        'property_no', 'dt_start_amc', 'dt_exp_amc', 'mac_address',
        'edr_id', 'remarks'
    )
    search_fields = ('reg_no', 'username', 'model_no', 'mac_address')
    list_filter = ('make', 'room_no', 'date_of_purchasing')
