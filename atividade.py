import os
import django

# Configura o ambiente do Django para rodar este script avulso
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.db import connection
from padaria.models import Categoria, Produto, Cliente, Pedido

print("=== 1. POPULANDO DADOS INICIAIS (CREATE) ===")
cat_paes = Categoria.objects.create(nome="Pães", descricao="Pães assados na hora")
cat_doces = Categoria.objects.create(nome="Doces", descricao="Bolos e tortas")

# CREATE (Inserindo produtos)
p1 = Produto.objects.create(nome="Pão Francês", preco=0.80, estoque=200, categoria=cat_paes)
p2 = Produto.objects.create(nome="Pão de Queijo", preco=3.50, estoque=80, categoria=cat_paes)
p3 = Produto.objects.create(nome="Bolo de Cenoura", preco=18.00, estoque=10, categoria=cat_doces)
print("Produtos inseridos com sucesso!\n")

print("=== 2. READ (LISTANDO PRODUTOS) ===")
todos_produtos = Produto.objects.all()
for p in todos_produtos:
    print(f"ID: {p.id} | {p.nome} | R$ {p.preco} | Estoque: {p.estoque}")

print("\n=== 3. UPDATE (ALTERANDO PREÇO DO PÃO DE QUEIJO) ===")
p2.preco = 4.00
p2.save()
print(f"Novo preço de {p2.nome}: R$ {Produto.objects.get(id=p2.id).preco}")

print("\n=== 4. DELETE (EXCLUINDO O BOLO DE CENOURA) ===")
p3.delete()
print("Bolo de Cenoura excluído! Produtos restantes:", Produto.objects.count())

print("\n=== 5. CONSULTA COM RELACIONAMENTO (JOIN ENTRE PRODUTO E CATEGORIA) ===")
# select_related faz o JOIN no banco trazendo dados das duas tabelas ligadas
produtos_com_categoria = Produto.objects.select_related('categoria').all()
for item in produtos_com_categoria:
    print(f"Produto: {item.nome} -> Categoria: {item.categoria.nome} ({item.categoria.descricao})")

print("\n=== SQL GERADO POR BAIXO DOS PANOS NA ÚLTIMA CONSULTA ===")
print(connection.queries[-1]['sql'])