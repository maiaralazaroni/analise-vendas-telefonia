"""
Análise de vendas de uma loja de telefonia (dados fictícios de 2025).

Passos:
1. Carrega o CSV num banco SQLite em memória.
2. Roda as consultas do arquivo consultas.sql.
3. Mostra os resultados e salva os gráficos na pasta graficos/.
"""
import os
import sqlite3

import matplotlib.pyplot as plt
import pandas as pd

AZUL = "#1f3a8a"
MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]


def carregar_consultas(caminho):
    """Separa o arquivo .sql em consultas, usando os comentários '-- name:'."""
    consultas, nome, linhas = {}, None, []
    for linha in open(caminho, encoding="utf-8"):
        if linha.startswith("-- name:"):
            if nome:
                consultas[nome] = "".join(linhas)
            nome, linhas = linha.split(":", 1)[1].strip(), []
        elif nome and not linha.startswith("--"):
            linhas.append(linha)
    consultas[nome] = "".join(linhas)
    return consultas


def reais(valor):
    return f"R$ {valor:,.0f}".replace(",", ".")


def main():
    if not os.path.exists("dados/vendas_2025.csv"):
        raise SystemExit("Base não encontrada. Rode antes: python gerar_dados.py")
    os.makedirs("graficos", exist_ok=True)  # cria a pasta se ela não existir

    vendas = pd.read_csv("dados/vendas_2025.csv")
    conexao = sqlite3.connect(":memory:")
    vendas.astype({"cliente_novo": str}).to_sql("vendas", conexao, index=False)

    consultas = carregar_consultas("consultas.sql")
    r = {nome: pd.read_sql(sql, conexao) for nome, sql in consultas.items()}

    for nome, tabela in r.items():
        print(f"\n=== {nome} ===")
        print(tabela.to_string(index=False))

    # Gráfico 1: faturamento por mês
    mensal = r["faturamento_mensal"]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    barras = ax.bar(MESES, mensal["faturamento"] / 1000, color=AZUL)
    ax.bar_label(barras, fmt="%.0f", fontsize=8)
    ax.set_title("Faturamento mensal em 2025 (R$ mil)", loc="left", fontweight="bold")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_yticks([])
    fig.tight_layout()
    fig.savefig("graficos/faturamento_mensal.png", dpi=150)

    # Gráfico 2: participação de cada categoria no faturamento
    cat = r["por_categoria"].sort_values("pct_faturamento")
    fig, ax = plt.subplots(figsize=(8, 3.8))
    barras = ax.barh(cat["categoria"], cat["pct_faturamento"], color=AZUL)
    ax.bar_label(barras, fmt="%.1f%%", padding=3)
    ax.set_title("Participação no faturamento por categoria", loc="left", fontweight="bold")
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.set_xticks([])
    fig.tight_layout()
    fig.savefig("graficos/categorias.png", dpi=150)

    # Gráfico 3: ranking de vendedores
    rank = r["ranking_vendedores"].sort_values("faturamento_anual")
    fig, ax = plt.subplots(figsize=(8, 3.8))
    barras = ax.barh(rank["vendedor"], rank["faturamento_anual"] / 1000, color=AZUL)
    ax.bar_label(barras, labels=[f"R$ {v:.0f} mil · meta em {m} meses"
                                 for v, m in zip(rank["faturamento_anual"] / 1000, rank["meses_meta_batida"])],
                 padding=3, fontsize=9)
    ax.set_title("Faturamento anual por vendedor", loc="left", fontweight="bold")
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.set_xticks([])
    ax.set_xlim(0, rank["faturamento_anual"].max() / 1000 * 1.6)
    fig.tight_layout()
    fig.savefig("graficos/vendedores.png", dpi=150)

    total = vendas["valor"].sum()
    print(f"\nFaturamento total: {reais(total)} em {len(vendas)} vendas "
          f"(ticket médio {reais(total / len(vendas))})")


if __name__ == "__main__":
    main()
