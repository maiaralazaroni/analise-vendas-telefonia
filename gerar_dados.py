"""
Gera uma base FICTÍCIA de vendas de uma loja de telefonia (ano de 2025).

Os dados são simulados, mas seguem a lógica de uma revenda real:
planos, internet, aparelhos e acessórios, vendidos por uma equipe com metas mensais.
"""
import csv
import os
import random
from datetime import date, timedelta

random.seed(42)  # mesma semente = mesma base sempre que rodar

VENDEDORES = ["Ana", "Bruno", "Carla", "Diego", "Elisa"]

# produto: (categoria, preço mínimo, preço máximo, peso de venda)
PRODUTOS = {
    "Plano Controle": ("Planos", 59.99, 89.99, 30),
    "Plano Pós-pago": ("Planos", 119.99, 249.99, 18),
    "Internet Fibra": ("Internet", 99.99, 179.99, 15),
    "Smartphone Intermediário": ("Aparelhos", 1299.00, 2199.00, 12),
    "Smartphone Premium": ("Aparelhos", 3999.00, 7999.00, 4),
    "Capa e Película": ("Acessórios", 39.90, 119.90, 25),
    "Fone Bluetooth": ("Acessórios", 99.90, 399.90, 10),
}

# alguns meses vendem mais (Dia das Mães, Black Friday, Natal)
SAZONALIDADE = {1: 0.8, 2: 0.8, 3: 0.9, 4: 0.9, 5: 1.2, 6: 1.0,
                7: 1.0, 8: 1.0, 9: 0.9, 10: 1.0, 11: 1.5, 12: 1.6}

CANAIS = ["Loja física", "WhatsApp", "Telefone"]


def main():
    linhas = []
    id_venda = 1
    dia = date(2025, 1, 1)
    while dia.year == 2025:
        if dia.weekday() != 6:  # loja fechada aos domingos
            qtd = int(random.gauss(9, 3) * SAZONALIDADE[dia.month])
            for _ in range(max(qtd, 0)):
                nome = random.choices(list(PRODUTOS), weights=[p[3] for p in PRODUTOS.values()])[0]
                categoria, pmin, pmax, _ = PRODUTOS[nome]
                linhas.append({
                    "id_venda": id_venda,
                    "data": dia.isoformat(),
                    "vendedor": random.choices(VENDEDORES, weights=[24, 18, 22, 16, 20])[0],
                    "produto": nome,
                    "categoria": categoria,
                    "canal": random.choices(CANAIS, weights=[65, 25, 10])[0],
                    "valor": round(random.uniform(pmin, pmax), 2),
                    "cliente_novo": random.random() < 0.35,
                })
                id_venda += 1
        dia += timedelta(days=1)

    os.makedirs("dados", exist_ok=True)  # cria a pasta se ela não existir
    with open("dados/vendas_2025.csv", "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=linhas[0].keys())
        escritor.writeheader()
        escritor.writerows(linhas)
    print(f"{len(linhas)} vendas geradas em dados/vendas_2025.csv")


if __name__ == "__main__":
    main()
