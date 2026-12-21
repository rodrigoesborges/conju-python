# Grupo 5 — Setor Externo

Loaders em `conju/grupos/g5_setor_externo.py`; cache em `cache/g5_setor_externo/`.

| Tarefa | Aluno | Feedback | Ajuste |
|---|---|---|---|
| Câmbio, reservas e balança | M./S.R. | Notebook entregue **vazio** | Implementado do zero, com validação empírica |
| Conta capital e financeira | Alanis Borges Silva | `conta_capital.py` com o mesmo código repetido 3×, janela fixa (2015–2026) e download em JSON | Incorporado uma vez, com SGS 22851/22864/22905/22966/22969 (mensal, US$ mi, desde 2015) |
| Dívida externa (Tabela XII.2) | P. H. L. Garcia | `divida_externa.ipynb` com séries corretas, mas a "Dívida Ampla" soma duas vezes o memo 24043 | Incorporado sem a "Dívida Ampla"; conferido 3684 = 21519 + 21520 = 21521 + 21522 e SGS 3546 = Ipeadata `BM12_RES12` |

**Ajustes e fontes escolhidas**:

- Câmbio: SGS 1 (R$/US$, diária) mensalizado pela média do mês.
- Reservas: Ipeadata BM12_RES12 — o SGS 3543 é anual; o SGS 3546 (mensal) bate **exatamente** com o BM12_RES12 (por isso a dívida externa reaproveita este cache) e o 3548 não confere; validado: **nov/2026 = 359.797 US$ mi**.
- Balança comercial FOB: Ipeadata BPAG12_BCX12/BCM12/BC12 (espelho mensal); validado — out/2026: X 37.887 / M 29.399,2 / saldo 8.487,8 US$ mi.
- Conta capital e financeira: SGS 22851 (Conta Capital), 22864 (Investimento Direto), 22905 (Investimento em Carteira), 22966 (Derivativos) e 22969 (Outros Investimentos), mensais em US$ mi desde 2015; itens da conta financeira com sinal invertido (positivo = entrada líquida); agregados Conta Financeira e Conta Capital e Financeira recalculados a partir dos itens; validado — nov/2026: Conta Capital 9,3 / Conta Financeira 1.471,8 / Conta Capital e Financeira 1.481,1 US$ mi. Reservas e erros e omissões ficam de fora, como no script original.
- Dívida externa: SGS 3684 (Bruta), 21519 (Curto Prazo), 21520 (Médio e Longo Prazo), 21521 (Setor Público), 21522 (Setor Privado) e 24043 (Empréstimos Intercompanhia), trimestralizados pelo último mês do trimestre desde 2013; Reservas Internacionais vêm do cache de reservas (SGS 3546 = Ipeadata) e a Dívida Líquida = Bruta − Reservas; validado — T3/2026: Bruta 424.019,11 / Líquida 61.198,11 / Reservas 362.821 US$ mi. A "Dívida Ampla" do notebook (Bruta + Intercompanhia) não foi incorporada porque o 24043 é um item memo já contido na dívida bruta; valores em US$ mi (o notebook exibia US$ bilhões).
