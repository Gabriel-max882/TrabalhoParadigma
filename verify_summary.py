import copy
from datetime import datetime
from types import MappingProxyType, SimpleNamespace


# ==========================================================
# 1. LÓGICA ORIGINAL (reproduzida fielmente de expense_manager.py)
#    Adaptada apenas para receber `data` em memória e retornar
#    a string que o original imprimiria com print().
# ==========================================================
def original_summary_month(data, month_arg):
    months = {
        1: "January", 2: "February", 3: "March", 4: "April",
        5: "May", 6: "June", 7: "July", 8: "August", 9: "September",
        10: "October", 11: "November", 12: "December",
    }
    if data:
        amounts = []
        summary = 0
        if month_arg in months:
            for key, value in data.items():
                month = value["date"]
                if month[6:7] == str(month_arg):  # BUG ORIGINAL
                    amounts.append(float(value["amount"]))
            summary = sum(amounts)
            for key, value in months.items():
                if key == month_arg:
                    return f"Total expenses for {value}: {summary}"
        else:
            return "Enter a valid month"
    else:
        return "There are no expenses to summary"


def original_summary_all(data):
    if data:
        amounts = []
        for key, value in data.items():
            amounts.append(float(value["amount"]))
        return f"Total expenses: {sum(amounts)}"
    return "There are no expenses to summary"


# ==========================================================
# 2. VERSÃO REFATORADA (Núcleo Puro — Paradigma Funcional)
# ==========================================================
MONTH_NAMES = MappingProxyType({
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August",
    9: "September", 10: "October", 11: "November", 12: "December",
})


def extract_month(date_str):
    try:
        return datetime.strptime(str(date_str), "%Y-%m-%d").month
    except ValueError:
        return None


def calculate_total(expenses, predicate=None):
    records = expenses.values()
    filtered = filter(predicate, records) if predicate else records
    return sum(float(item["amount"]) for item in filtered)


def summarize_expenses(expenses, month=None):
    if month is None:
        return {
            "scope": "all",
            "label": "Total expenses",
            "total": calculate_total(expenses),
        }
    if month not in MONTH_NAMES:
        raise ValueError(f"Invalid month: {month}")

    month_predicate = lambda item: extract_month(item.get("date", "")) == month
    total = calculate_total(expenses, predicate=month_predicate)
    return {
        "scope": "month",
        "label": f"Total expenses for {MONTH_NAMES[month]}",
        "total": total,
    }


# ==========================================================
# 3. BATERIA DE TESTES COMPARATIVOS
# ==========================================================
def run_tests():
    # Caso 1: Mês típico (maio) e resumo geral
    data_tipico = {
        "1": {"date": "2025-05-03", "description": "Bread", "amount": "50.0"},
        "2": {"date": "2025-05-18", "description": "Coffee", "amount": "25.5"},
        "3": {"date": "2025-04-10", "description": "Books", "amount": "100.0"},
    }
    orig_all = original_summary_all(data_tipico)
    ref_all = summarize_expenses(data_tipico)
    orig_may = original_summary_month(data_tipico, 5)
    ref_may = summarize_expenses(data_tipico, month=5)

    assert ref_all["total"] == 175.5
    assert ref_may["total"] == 75.5
    assert orig_all == f"{ref_all['label']}: {ref_all['total']}"
    assert orig_may == f"{ref_may['label']}: {ref_may['total']}"
    print("[OK] Caso 1 — Típico (Geral e Maio): ambas as versões concordam (175.5 e 75.5)")

    # Caso 2: Bug em meses de 2 dígitos (10, 11, 12)
    data_fim_ano = {
        "1": {"date": "2025-10-05", "description": "Internet", "amount": "120.0"},
        "2": {"date": "2025-11-12", "description": "Gym", "amount": "80.0"},
        "3": {"date": "2025-12-20", "description": "Gift", "amount": "200.0"},
    }
    assert original_summary_month(data_fim_ano, 10) == "Total expenses for October: 0"
    assert summarize_expenses(data_fim_ano, month=10)["total"] == 120.0
    assert summarize_expenses(data_fim_ano, month=11)["total"] == 80.0
    assert summarize_expenses(data_fim_ano, month=12)["total"] == 200.0
    print("[OK] Caso 2 — Meses 10/11/12: original retorna 0; refatorada retorna 120.0, 80.0, 200.0")

    # Caso 3: Colisão de janeiro (1) com novembro (11)
    data_colisao = {
        "1": {"date": "2025-01-15", "description": "Lunch", "amount": "30.0"},
        "2": {"date": "2025-11-15", "description": "Shoes", "amount": "90.0"},
    }
    assert original_summary_month(data_colisao, 1) == "Total expenses for January: 120.0"
    assert summarize_expenses(data_colisao, month=1)["total"] == 30.0
    print("[OK] Caso 3 — Colisão Jan/Nov: original soma errado (120.0); refatorada retorna 30.0")

    # Caso 4: Fronteiras (dicionário vazio e mês inválido)
    assert summarize_expenses({})["total"] == 0.0
    try:
        summarize_expenses(data_tipico, month=13)
        raise AssertionError("Deveria lançar ValueError para mês 13")
    except ValueError:
        pass
    print("[OK] Caso 4 — Fronteiras: base vazia retorna 0.0 e mês 13 lança ValueError")

    # Caso 5: Pureza, imutabilidade da entrada e transparência referencial
    snapshot = copy.deepcopy(data_tipico)
    r1 = summarize_expenses(data_tipico, month=5)
    r2 = summarize_expenses(data_tipico, month=5)
    assert r1 == r2
    assert data_tipico == snapshot
    print("[OK] Caso 5 — Pureza e transparência referencial verificadas sem mutação!")

    print("\nTodos os testes passaram com sucesso.")


if __name__ == "__main__":
    run_tests()