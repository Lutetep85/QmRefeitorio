from django import forms
from .models import SugestaoPrato

class SugestaoPratoForm(forms.ModelForm):
    class Meta:
        model = SugestaoPrato
        fields = ['nome_prato', 'descricao']
        widgets = {
            'nome_prato': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do prato sugerido'
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descreva o prato em detalhes...',
                'rows': 4
            }),
        }