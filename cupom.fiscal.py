
print("==============================")
print("       MERCADO CENTRAL        ")
print("CNPJ: 00.000.000/0001-00")
print("------------------------------")

print(f"{'ITEM':<19}{'VALOR':>10}")

produtos = [
    ("Cafe", 8.90),
    ("Pao", 2.50),
    ("Queijo", 12.00),
    ("Leite", 5.49)
]

total = 0

for item, valor in produtos:
    print(f"{item:<19}R$ {valor:>5.2f}".replace(".", ","))
    total += valor

print("------------------------------")
print(f"{'TOTAL':<19}R$ {total:>5.2f}".replace(".", ","))
print("==============================")

print("Pagamento aprovado.")
print("Obrigado e volte sempre!")
