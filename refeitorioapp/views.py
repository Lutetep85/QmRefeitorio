from django.shortcuts import render
from .models import Cardapio
from datetime import date
from django.db.models import Sum, Count
from django.utils import timezone
from .models import Consumo
from django.db.models import Sum, Count
from django.utils import timezone
from .models import Consumo
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import SugestaoPrato
from .forms import SugestaoPratoForm

@login_required
def sugerir_prato(request):
    if request.method == 'POST':
        form = SugestaoPratoForm(request.POST)
        if form.is_valid():
            sugestao = form.save(commit=False)
            sugestao.usuario = request.user
            sugestao.save()
            messages.success(request, 'Sugestão enviada com sucesso! Obrigado.')
            return redirect('sugerir_prato')
    else:
        form = SugestaoPratoForm()
    
    return render(request, 'sugerir_prato.html', {'form': form})

def relatorio_consumo_semanal(request):
    hoje = timezone.now().date()
    semana_passada = hoje - timezone.timedelta(days=7)
    
    consumos = Consumo.objects.filter(
        data_refeicao__range=[semana_passada, hoje]
    ).values('cardapio_prato__prato__nome').annotate(
        total_servido=Sum('quantidade_servida')
    ).order_by('-total_servido')
    
    return render(request, 'relatorio_consumo.html', {'consumos': consumos})

def cardapio_atual(request):
    hoje = date.today()
    cardapio = Cardapio.objects.filter(data_inicio__lte=hoje, data_fim__gte=hoje, publicado=True).first()
    return render(request, 'cardapio.html', {'cardapio': cardapio})

def home(request):
    return render(request, 'index.html')
# Create your views here.
def menu(request):
    cardapio_semanal = {
        'segunda': ['Feijão', 'Arroz Integral', 'Frango Grelhado', 'Salada Verde'],
        'terca': ['Feijão', 'Arroz', 'Carne Assada', 'Legumes Refogados'],
        'quarta': ['Feijão', 'Arroz', 'Peixe Assado', 'Vegetais no Vapor'],
        'quinta': ['Feijão', 'Arroz', 'Ovos Cozidos', 'Salada de Grãos'],
        'sexta': ['Feijão', 'Arroz', 'Lasanha Vegetariana', 'Salada Caprese']
    }
    return render(request, 'menu.html', {'cardapio': cardapio_semanal})

def horarios(request):
    return render(request, 'horarios.html')

def contato(request):
    return render(request, 'contato.html')

def administracao(request):
    return render(request, 'admin.html')