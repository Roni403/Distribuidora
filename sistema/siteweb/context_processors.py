# siteweb/context_processors.py

from .models import Carrinho

def carrinho_context(request):
    # Pega o carrinho (exemplo simples: id=1)
    carrinho, created = Carrinho.objects.get_or_create(id=1)

    # Calcula a quantidade total de itens no carrinho
    total_itens = sum(item.quantidade for item in carrinho.itens.all())

    return {
        'carrinho': carrinho,
        'carrinho_count': total_itens
    }
