from django import forms

class CalculatorForm(forms.Form):
    expression = forms.CharField(
        label="Misolni kiriting", 
        widget=forms.TextInput(attrs={'placeholder': 'Masalan: (2+2)*5'})
    )