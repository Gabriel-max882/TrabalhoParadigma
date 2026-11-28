# Análise e Evolução — Expense Tracker CLI

Repositório desenvolvido para o trabalho final da disciplina **Paradigmas de Programação (2026.2)** — UNINASSAU.

## Projeto Original
- **Repositório:** [Alvix11/Expense-Tracker-CLI](https://github.com/Alvix11/Expense-Tracker-CLI)
- **Autor:** Alvin Angulo (2025)
- **Licença:** MIT License (preservada neste repositório)
- **Commit analisado:** `[inserir hash do commit]`

## Recorte e Melhoria Realizada
O estudo analisa o módulo de sumarização de despesas (`summary_expense` e `summary_expense_for_month` em `expense_manager.py`).

- **Problema identificado:** na filtragem mensal, a condição `month[6:7] == str(args.month)` capturava apenas o segundo dígito do mês no formato `YYYY-MM-DD`, fazendo outubro, novembro e dezembro retornarem `0` e somando gastos de novembro em janeiro e de dezembro em fevereiro.
- **Alteração aplicada:** extração da lógica de cálculo para o módulo puro `expense_summary.py` (funções puras, função de alta ordem com predicado, `datetime.strptime` e dicionário imutável `MappingProxyType`), mantendo leitura de arquivo e saída no console apenas nas bordas (`expense_manager.py`).

## Estrutura dos Arquivos
- `original/` (ou `expense_manager.py` original): código-fonte original analisado.
- `expense_summary.py`: núcleo funcional refatorado.
- `verify_summary.py`: script automatizado que compara a versão original e a refatorada em casos típicos, meses de dois dígitos, colisões e fronteiras.

## Como Executar e Verificar
Requer **Python 3.7+** (sem bibliotecas externas).

```bash
python verify_summary.py
