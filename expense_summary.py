from datetime import datetime
from types import MappingProxyType

# Constante imutável (substitui recriação de dict a cada chamada)
MONTH_NAMES = MappingProxyType({
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August",
    9: "September", 10: "October", 11: "November", 12: "December",
})

def extract_month(date_str):
    """Função pura: extrai o mês inteiro (1..12) de uma data ISO YYYY-MM-DD."""
    try:
        return datetime.strptime(str(date_str), "%Y-%m-%d").month
    except ValueError:
        return None

def calculate_total(expenses, predicate=None):
    """Função pura de alta ordem: soma valores filtrados sem listas mutáveis."""
    records = expenses.values()
    filtered = filter(predicate, records) if predicate else records
    return sum(float(item["amount"]) for item in filtered)

def summarize_expenses(expenses, month=None):
    """Orquestrador puro para resumo geral ou mensal (transparência referencial)."""
    if month is None:
        return {"scope": "all", "label": "Total expenses", "total": calculate_total(expenses)}

    if month not in MONTH_NAMES:
        raise ValueError(f"Invalid month: {month}")

    month_predicate = lambda item: extract_month(item.get("date", "")) == month
    total = calculate_total(expenses, predicate=month_predicate)
    return {"scope": "month", "label": f"Total expenses for {MONTH_NAMES[month]}", "total": total}