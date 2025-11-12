from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'promocao')  # agora mostra também se está em promoção
    list_filter = ('promocao',)  # permite filtrar produtos em promoção
    list_editable = ('promocao',)  # permite marcar/desmarcar diretamente na lista do admin
