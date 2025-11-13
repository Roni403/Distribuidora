from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('produtos/', views.ver_produtos, name='produtos'),  # mostra todos os produtos
    path('carrinho/', views.ver_carrinho, name='carrinho'),  # mostra itens do carrinho
    path('adicionar/<int:produto_id>/', views.adicionar_ao_carrinho, name='adicionar_ao_carrinho'),
    path('remover/<int:item_id>/', views.remover_do_carrinho, name='remover_do_carrinho'),
    path('pagamento/', views.pagamento, name='pagamento'),
]
