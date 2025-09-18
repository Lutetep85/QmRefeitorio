from django.contrib import admin
from django.utils.html import format_html
from .models import Prato, Cardapio, CardapioPrato, Avaliacao, Ingrediente, PratoIngrediente, Refeicao, CategoriaPrato, Consumo, SugestaoPrato

class PratoIngredienteInline(admin.TabularInline):
    model = PratoIngrediente
    extra = 1    

class AvaliacaoInline(admin.TabularInline):
    model = Avaliacao
    extra = 1
    fields = ("usuario", "nota", "comentario", "criado_em")
    readonly_fields = ("criado_em",)

class ConsumoInline(admin.TabularInline):
    model = Consumo
    extra = 1
    max_num = 1
    fields = ('quantidade_servida', 'data_refeicao')
    readonly_fields = ('data_registro',)

# -----------REFEIÇÃO -------------
@admin.register(Refeicao)
class RefeicaoAdmin(admin.ModelAdmin):
    list_display = ('get_tipo_display', 'horario')
    list_filter = ('tipo',)
    ordering = ('horario',)
    search_fields = ('tipo',)

    def get_tipo_display(self, obj):
        return obj.get_tipo_display()
    get_tipo_display.short_descriptio = "Tipo de Refeição"
    get_tipo_display.admin_order_field = 'tipo'

# ----------PRATO ----------------
@admin.register(Prato)
class PratoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preview_popup','categoria', 'criado_em')
    search_fields = ('nome','descricao')
    list_filter = ('categoria',"criado_em")
    readonly_fields = ('preview_popup',)
    inlines = [PratoIngredienteInline, AvaliacaoInline]


    def preview_popup(self, obj):
        if obj.imagem:
            return format_html(
                '<img src="{}" data-full="{}" class="popup-img" '
                'width="80" height="60" style="object-fit:cover;border-radius:8px;cursor:pointer;" />',
                obj.imagem.url,
                obj.imagem.url
            )
        return "Sem Imagem"
    preview_popup.short_description = "Imagem"

    class Media:
        css = {"all": ("admin_custom/custom.css",)}
        js = ("admin_custom/custom.js",)

# ----------INLINE DE PRATOS NO CARDAPIO -----------
class CardapioPratoInline(admin.TabularInline):
    model = CardapioPrato
    extra = 2
    autocomplete_fields = ["prato", "refeicao"]
    fields = ("dia", "refeicao", "prato", "preview_popup")

    readonly_fields = ("preview_popup",)

    def preview_popup(self, obj):
        if obj.prato and obj.prato.imagem:
            return format_html(
                '<img src="{}" data-full="{}" class="popup-img" '
                'width="60" height="45" style="object-fit:cover;border-radius:6px;cursor:pointer;" />',
                obj.prato.imagem.url,
                obj.prato.imagem.url
            )
        return "Sem Imagem"
    preview_popup.short_description = "Imagem do Prato"

# ------------- CARDÁPIO -----------------
@admin.register(Cardapio)
class CardapioAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data_inicio', 'data_fim', 'publicado', "qtd_pratos")
    list_filter = ('publicado', 'data_inicio')
    search_fields = ('titulo',)
    inlines = [CardapioPratoInline]


    def qtd_pratos(self, obj):
        return obj.pratos.count()
    qtd_pratos.short_description = "Nº Pratos"


    def pratos_list(self, obj):
        pratos = obj.pratos.all()[:4]
        return ", ".join([p.nome for p in pratos]) if pratos else "--"
    pratos_list.short_description = "Pratos (resumo)"

    #list_display = ("titulo", "data_inicio", "data_fim", "publicado", "pratos_list")

@admin.register(CardapioPrato)
class CardapioPratoAdmin(admin.ModelAdmin):
    list_display = ('dia', 'tipo_refeicao', 'prato', 'cardapio_titulo')
    list_filter = ('dia', 'refeicao', 'cardapio')  # Apenas campos diretos
    search_fields = ('prato__nome', 'cardapio__titulo')
    autocomplete_fields = ['cardapio', 'prato', 'refeicao']
    ordering = ['-dia', 'refeicao__horario']
    inlines = [ConsumoInline]
    
    def tipo_refeicao(self, obj):
        return obj.refeicao.get_tipo_display() if obj.refeicao else "Não definido"
    tipo_refeicao.short_description = "Tipo de Refeição"
    
    def cardapio_titulo(self, obj):
        return obj.cardapio.titulo
    cardapio_titulo.short_description = "Cardápio"

@admin.register(CategoriaPrato)
class CategoriaPratoAdmin(admin.ModelAdmin):
    list_display = ("nome", "descricao_resumida")
    search_fields = ("nome", "descricao")
    list_per_page = 20
    
    def descricao_resumida(self, obj):
        if obj.descricao and len(obj.descricao) > 50:
            return f"{obj.descricao[:50]}..."
        return obj.descricao or "Sem descrição"
    descricao_resumida.short_description = "Descrição"

@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ("prato", "usuario", "nota", "comentario", "criado_em")
    list_filter = ("nota", "prato", "criado_em")
    search_fields = ("usuario", "comentario")

@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ("nome", "descricao")
    search_fields = ("nome",)

@admin.register(Consumo)
class ConsumoAdmin(admin.ModelAdmin):
    list_display = ('data_refeicao', 'prato_nome', 'refeicao_tipo', 'quantidade_servida', 'data_registro')
    list_filter = ('data_refeicao', 'cardapio_prato__refeicao', 'cardapio_prato__cardapio')
    search_fields = ('cardapio_prato__prato__nome', 'cardapio_prato__cardapio__titulo')
    date_hierarchy = 'data_refeicao'
    list_per_page = 50
    
    def prato_nome(self, obj):
        return obj.cardapio_prato.prato.nome
    prato_nome.short_description = "Prato"
    prato_nome.admin_order_field = 'cardapio_prato__prato__nome'
    
    def refeicao_tipo(self, obj):
        return obj.cardapio_prato.refeicao.get_tipo_display() if obj.cardapio_prato.refeicao else "Não definido"
    refeicao_tipo.short_description = "Refeição"
    refeicao_tipo.admin_order_field = 'cardapio_prato__refeicao__tipo'

@admin.register(SugestaoPrato)
class SugestaoPratoAdmin(admin.ModelAdmin):
    list_display = ('nome_prato', 'usuario', 'aprovado', 'criado_em', 'atualizado_em')
    list_filter = ('aprovado', 'criado_em', 'usuario')
    search_fields = ('nome_prato', 'descricao', 'usuario__username')
    list_editable = ('aprovado',)
    readonly_fields = ('criado_em', 'atualizado_em')
    list_per_page = 20
    
    fieldsets = (
        (None, {
            'fields': ('usuario', 'nome_prato', 'descricao', 'aprovado')
        }),
        ('Datas', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )

    actions = ['aprovar_sugestoes', 'reprovar_sugestoes']

    def aprovar_sugestoes(self, request, queryset):
        atualizadas = queryset.update(aprovado=True)
        self.message_user(request, f"{atualizadas} sugestões foram aprovadas.")
    aprovar_sugestoes.short_description = "Aprovar sugestões selecionadas"

    def reprovar_sugestoes(self, request, queryset):
        atualizadas = queryset.update(aprovado=False)
        self.message_user(request, f"{atualizadas} sugestões foram reprovadas.")
    reprovar_sugestoes.short_description = "Reprovar sugestões selecionadas"

