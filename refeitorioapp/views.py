from django.shortcuts import render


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