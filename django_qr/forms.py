from django import forms

class QRCodeForm(forms.Form):
    resturant_name = forms.CharField(
        max_length=100,
        label='Restaurant Name',
          widget=forms.TextInput(attrs={
              'class': 'form-control',
              'placeholder': 'Enter restaurant name'})
    )
    url = forms.URLField(
        label='Menu URL', 
        max_length=200,
        widget=forms.URLInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter the URL of the online menu'})
        )
    