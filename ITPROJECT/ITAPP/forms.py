from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'
        widgets = {
            'date_of_purchasing': forms.DateInput(attrs={'type': 'date'}),
            'dt_start_amc': forms.DateInput(attrs={'type': 'date'}),
            'dt_exp_amc': forms.DateInput(attrs={'type': 'date'}),
        }
