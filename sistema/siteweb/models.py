from django.db import models
import uuid  # Para gerar código único de pagamento

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.ImageField(upload_to='produtos/')
    promocao = models.BooleanField(default=False)  # ✅ Indica se o produto está em promoção

    def __str__(self):
        return self.nome


# ----------------------------
# Carrinho e ItemCarrinho
# ----------------------------

class Carrinho(models.Model):
    produtos = models.ManyToManyField(Produto, through='ItemCarrinho')
    criado_em = models.DateTimeField(auto_now_add=True)

    def total(self):
        # Calcula o total do carrinho somando o subtotal de cada item
        return sum(item.subtotal() for item in self.itens.all())

    def __str__(self):
        return f"Carrinho {self.id} - {self.criado_em.strftime('%d/%m/%Y %H:%M')}"


class ItemCarrinho(models.Model):
    carrinho = models.ForeignKey(Carrinho, related_name='itens', on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.produto.preco * self.quantidade

    def __str__(self):
        return f"{self.quantidade} x {self.produto.nome}"


# ----------------------------
# Pagamento 💳
# ----------------------------

class Pagamento(models.Model):
    METODOS = [
        ('PIX', 'PIX'),
        ('CARTAO', 'Cartão de Crédito'),
    ]

    STATUS = [
        ('PENDENTE', 'Pendente'),
        ('CONCLUIDO', 'Concluído'),
        ('CANCELADO', 'Cancelado'),
    ]

    carrinho = models.ForeignKey(Carrinho, on_delete=models.CASCADE)
    codigo_pagamento = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    metodo = models.CharField(max_length=20, choices=METODOS)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS, default='PENDENTE')
    data_pagamento = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pagamento {self.codigo_pagamento} - {self.metodo} ({self.status})"
