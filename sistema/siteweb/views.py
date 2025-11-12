from django.shortcuts import render, get_object_or_404, redirect
from .models import Produto, Carrinho, ItemCarrinho

# -------------------------------
# Página inicial (Home)
# -------------------------------
def home(request):
    produtos = Produto.objects.all()
    promocoes = Produto.objects.filter(promocao=True)
    return render(request, 'home.html', {'produtos': produtos, 'promocoes': promocoes})

# -------------------------------
# Página de todos os produtos
# -------------------------------
def ver_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos.html', {'produtos': produtos})

# -------------------------------
# Adicionar produto ao carrinho
# -------------------------------
def adicionar_ao_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)

    # Exemplo simples: um carrinho único
    carrinho, created = Carrinho.objects.get_or_create(id=1)
    item, created = ItemCarrinho.objects.get_or_create(carrinho=carrinho, produto=produto)
    
    if not created:
        item.quantidade += 1
        item.save()

    return redirect('carrinho')

# -------------------------------
# Remover item do carrinho
# -------------------------------
def remover_do_carrinho(request, item_id):
    item = get_object_or_404(ItemCarrinho, id=item_id)
    item.delete()
    return redirect('carrinho')

# -------------------------------
# Visualizar carrinho
# -------------------------------
def ver_carrinho(request):
    carrinho, created = Carrinho.objects.get_or_create(id=1)
    return render(request, 'carrinho.html', {'carrinho': carrinho})
