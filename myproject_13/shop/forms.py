from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'rating']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
