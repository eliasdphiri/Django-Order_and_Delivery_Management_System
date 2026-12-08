from django import forms
from .models import Product, Order


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'weight']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # The model columns are nullable, but a product needs all three values.
        for field in self.fields.values():
            field.required = True

    def clean_weight(self):
        weight = self.cleaned_data['weight']
        if weight <= 0:
            raise forms.ValidationError('Weight must be greater than zero.')
        return weight


class OrderForm(forms.ModelForm):
    order_quantity = forms.IntegerField(min_value=1)

    class Meta:
        model = Order
        fields = ['product', 'order_quantity']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # The model column is nullable, but an order needs a product.
        self.fields['product'].required = True
