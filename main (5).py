valor = float(input("Digite o valor inicial: "))
taxa = float(input("Digite a taxa de juros anual (%): "))
anos = int(input("Digite o número de anos: "))

taxa = taxa / 100  # converter para decimal

for ano in range(1, anos + 1):
    valor = valor * (1 + taxa)
    print(f"Ano {ano}: {valor:.2f}")