from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Produto, Carrinho, ItemCarrinho, Pagamento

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
# Adicionar produto ao carrinho (AJAX)
# -------------------------------
def adicionar_ao_carrinho(request, produto_id):
    if request.method == "POST":
        produto = get_object_or_404(Produto, id=produto_id)

        # Carrinho único por enquanto (exemplo)
        carrinho, created = Carrinho.objects.get_or_create(id=1)
        item, created = ItemCarrinho.objects.get_or_create(carrinho=carrinho, produto=produto)
        
        if not created:
            item.quantidade += 1
            item.save()

        return JsonResponse({'success': True})

    return JsonResponse({'success': False}, status=400)

# -------------------------------
# Remover item do carrinho
# -------------------------------
def remover_do_carrinho(request, item_id):
    item = get_object_or_404(ItemCarrinho, id=item_id)
    item.delete()
    return JsonResponse({'success': True})

# -------------------------------
# Visualizar carrinho
# -------------------------------
def ver_carrinho(request):
    carrinho, created = Carrinho.objects.get_or_create(id=1)
    return render(request, 'carrinho.html', {'carrinho': carrinho})

# -------------------------------
# Página de pagamento
# -------------------------------
def pagamento(request):
    carrinho, created = Carrinho.objects.get_or_create(id=1)
    total = carrinho.total()  # total dos produtos no carrinho

    if request.method == "POST":
        metodo = request.POST.get("metodo")
        pagamento = Pagamento.objects.create(
            carrinho=carrinho,
            metodo=metodo,
            valor_total=total
        )

        # Exemplo simples: gerar QR code fictício (pode ser imagem ou texto)
        qr_code_link = f"https://api.qrserver.com/v1/create-qr-code/?data=Pagamento%20ID%20{pagamento.id}%20-%20Total%20R${total}&size=200x200"

        pagamento.qr_code = qr_code_link
        pagamento.save()

        return render(request, "pagamento_confirmado.html", {
            "pagamento": pagamento,
            "qr_code": qr_code_link
        })

    return render(request, "pagamento.html", {"carrinho": carrinho, "total": total})
