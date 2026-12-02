# 📊 Análise de Vendas – Loja de Telefonia

Análise de um ano de vendas de uma loja de telefonia usando **SQL** e **Python**, para responder perguntas que um gerente comercial faz todo mês: quanto vendemos, o que mais fatura, quem bateu a meta e por onde o cliente compra.

> Trabalhei 7 anos em uma revenda de telefonia. Este projeto transforma as perguntas que eu ouvia no dia a dia em consultas e gráficos.
> **Os dados são fictícios**, gerados pelo script `gerar_dados.py`, mas seguem a lógica de uma loja real.

## 🔎 Principais resultados

| Indicador | Resultado |
|---|---|
| Faturamento total em 2025 | **R$ 1,40 milhão** em 2.797 vendas |
| Ticket médio | **R$ 501** |
| Melhor mês | **Dezembro** (R$ 210 mil), seguido de Maio e Novembro |
| Categoria que mais fatura | **Aparelhos**: 78,5% do faturamento com só 15% das vendas |
| Clientes recorrentes | **64%** das vendas |

![Faturamento mensal](graficos/faturamento_mensal.png)

**O que isso mostra:** as datas comerciais (Dia das Mães, Black Friday e Natal) concentram o faturamento. Vale reforçar estoque e equipe nesses meses.

![Categorias](graficos/categorias.png)

**O que isso mostra:** planos e acessórios saem muito, mas valem pouco. Oferecer acessório junto com cada aparelho é a forma mais rápida de subir o ticket médio.

![Vendedores](graficos/vendedores.png)

**O que isso mostra:** com meta de R$ 30 mil por mês, ninguém bateu a meta em mais da metade do ano. A meta pode estar alta para meses fracos, e o Diego precisa de acompanhamento.

## 🛠️ Tecnologias

- **SQL (SQLite):** agregações, `CASE WHEN`, subconsultas e CTE (`WITH`)
- **Python:** pandas para os dados e matplotlib para os gráficos

## ▶️ Como rodar

```bash
pip install pandas matplotlib
python gerar_dados.py   # cria dados/vendas_2025.csv
python analise.py       # roda as consultas e salva os gráficos
```

## 📁 Estrutura

```
├── gerar_dados.py      # cria a base fictícia
├── consultas.sql       # as 5 perguntas de negócio em SQL
├── analise.py          # executa o SQL e gera os gráficos
├── dados/              # base em CSV
└── graficos/           # imagens geradas
```

## 📬 Contato

**Maiara Lazaroni** · [LinkedIn](https://linkedin.com/in/maiara-b-122402197) · maiarabento59@gmail.com
