from django.db import models
from django.contrib.auth.models import User

class CategoriaPrato(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome

class Ingrediente(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome

class Refeicao(models.Model):
    # Escolhas Pre-definidas
    TIPO_REFEICAO = [
        ('CAFE_MANHA', 'Café da Manhã'),
        ('LANCHE_MANHA', 'Lanche da Manhã'),
        ('ALMOCO', 'Almoço'),
        ('LANCHE_TARDE', 'Lanche de Tarde'),
        ('JANTAR', 'Jantar'),
        ('CEIA', 'Ceia'),
    ]

    HORARIO_PADRAO = {
        'CAFE_MANHA': '07:00',
        'LANCHE_MANHA': '10:00',
        'ALMOCO': '12:00',
        'LANCHE_TARDE': '15:00',
        'JANTAR': '18:00',
        'CEIA': '21:00',
    }

    tipo = models.CharField(
        max_length=20,
        choices=TIPO_REFEICAO,
        unique=True,
        help_text="Tipo de refeição"
    )

    horario = models.TimeField(help_text="Horário padrão desta refeição")

    class Meta:
        verbose_name = "Refeição"
        verbose_name_plural = "Refeições"
        ordering = ["horario"]

    def __str__(self):
        return self.get_tipo_display()
    
    def save(self, *args, **kwargs):
        if not self.horario and self.tipo in self.HORARIO_PADRAO:
            from datetime import time
            hora_str = self.HORARIO_PADRAO[self.tipo]
            horas, minutos = map(int, hora_str.split(':'))
            self.horario = time(horas, minutos)
        super().save(*args, **kwargs)

class Prato(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    imagem = models.ImageField(upload_to="pratos/", blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    categoria = models.ForeignKey(
        "CategoriaPrato",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pratos"
    )
    
    def __str__(self):
        return self.nome


class Cardapio(models.Model):
    titulo = models.CharField(max_length=200, help_text="Ex: Cardápio Semana 1 - Março/2025")
    data_inicio = models.DateField(help_text="Data de início do cardápio (ex: 01/03/2025)")
    data_fim = models.DateField(help_text="Data fim do cardápio (ex: 14/03/2025)")
    publicado = models.BooleanField(default=False, help_text="Marque se o cardápio já pode ser exibido no site")
    

    def __str__(self):
        return f"{self.titulo} ({self.data_inicio} até {self.data_fim})"


class CardapioPrato(models.Model):
    cardapio = models.ForeignKey(Cardapio, on_delete=models.CASCADE)
    prato = models.ForeignKey(Prato, on_delete=models.CASCADE)
    dia = models.DateField(help_text="Dia específico em que este prato será servido")

    class Meta:
        unique_together = ("cardapio", "prato", "dia")
        ordering = ["dia"]


    def __str__(self):
        return f"{self.dia} - {self.prato.nome} ({self.cardapio.titulo})"
    
class CardapioPrato(models.Model):
    cardapio = models.ForeignKey(Cardapio, on_delete=models.CASCADE)
    prato = models.ForeignKey(Prato, on_delete=models.CASCADE)
    dia = models.DateField(help_text="Dia específico em que este prato será servido")
    refeicao = models.ForeignKey(
        Refeicao, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        help_text="Refeição em que este prato será servido"
    )

    class Meta:
        unique_together = ("cardapio", "prato", "dia", "refeicao")
        ordering = ["dia", "refeicao__horario"]

    def __str__(self):
        refeicao_str = f" - {self.refeicao.get_tipo_display()}" if self.refeicao else ""
        return f"{self.dia}{refeicao_str} - {self.prato.nome}"

    @property
    def tipo_refeicao(self):
        return self.refeicao.get_tipo_display() if self.refeicao else "Não definido"
    
class Avaliacao(models.Model):
    prato = models.ForeignKey("Prato", on_delete=models.CASCADE, related_name="avaliacoes")
    usuario = models.CharField(max_length=100, help_text="Nome ou identificador do funcionario")
    comentario = models.TextField(blank=True, null=True)
    nota = models.PositiveSmallIntegerField(
        choices=[(i, f"{i} Estrela{'s' if i > 1 else ''}") for i in range(1, 6)],
        help_text="De 1 a 5 Estrelas"
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]


    def __str__(self):
        return f"{self.usuario} - {self.prato.nome} ({self.nota}⭐)"
    
    
class PratoIngrediente(models.Model):
    prato = models.ForeignKey("Prato", on_delete=models.CASCADE)
    ingrediente = models.ForeignKey("Ingrediente", on_delete=models.CASCADE)
    quantidade = models.CharField(max_length=50, help_text="Ex: 200g, 2 colheres, 1 unidade")

    class Meta:
        unique_together = ("prato", "ingrediente")


    def __str__(self):
        return f"{self.ingrediente.nome} em {self.Prato.nome} ({self.quantidade})"
    
class Consumo(models.Model):
    cardapio_prato = models.ForeignKey("CardapioPrato", on_delete=models.CASCADE, related_name="consumos")
    quantidade_servida = models.PositiveIntegerField(default=0, help_text="Quantidade de porções servidas")
    data_registro = models.DateTimeField(auto_now_add=True)
    data_refeicao = models.DateField(help_text="Data em que a refeição foi servida")

    class Meta:
        verbose_name = "Consumo"
        verbose_name_plural = "Consumos"
        ordering = ["-data_refeicao", "-data_registro"]
        unique_together = ("cardapio_prato", "data_refeicao")

    def __str__(self):
        return f"{self.quantidade_servida} porções de {self.cardapio_prato} em {self.data_refeicao}"
    
    @classmethod
    def total_por_semana(cls, ano, semana):
        from django.db.models import Sum
        return cls.objects.filter(
            data_refeicao__year=ano,
            data_refeicao__week=semana
        ).aggregate(total=Sum('quantidade_servida'))['total'] or 0
    
    @classmethod
    def total_por_prato(cls, prato_nome):
        from django.db.models import Sum
        return cls.objects.filter(
            cardapio_prato__prato__nome__icontains=prato_nome
        ).aggregate(total=Sum('quantidade_servida'))['total'] or 0

class SugestaoPrato(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sugestoes")
    nome_prato = models.CharField(max_length=100, help_text="Nome do prato sugerido")
    descricao = models.TextField(blank=True, null=True, help_text="Descrição detalhada do prato")
    aprovado = models.BooleanField(default=False, help_text="Marcar se a sugestao foi aprovada")
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Sugestão de Prato"
        verbose_name_plural = "Sugestões de Pratos"
        ordering = ["-criado_em"]

        def __str__(self):
            return f"{self.nome_prato} (por {self.usuario.username})"

Prato.add_to_class('ingrediente', models.ManyToManyField(
    Ingrediente,
    through="PratoIngrediente",
    related_name="pratos"
))

# ManyToManyField para Cardapio  
Cardapio.add_to_class('pratos', models.ManyToManyField(
    Prato,
    through="CardapioPrato",
    related_name="cardapios"
))


