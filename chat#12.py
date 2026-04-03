def analyze_transaction(transactions):
    count = len(transactions)
    sum_positives = 0
    sum_negatives = 0
    largest_income = None
    largest_expense = None

    category_breakdown = {}

    for t in transactions:
        cat = t["category"]
        amount = t["amount"]
        
        if amount > 0:
            sum_positives += amount

        elif amount < 0:
            sum_negatives += amount


        if cat not in category_breakdown:
            category_breakdown[cat] = 0
        category_breakdown[cat] += amount

        if amount > 0:
            if largest_income is None or amount > largest_income:
                largest_income = amount
        elif amount < 0:
            if largest_expense is None or amount < largest_expense:
                largest_expense = amount
 

        net_income = sum_positives + sum_negatives

    return {
        "total_transactions": count,
        "total_income": sum_positives,
        "total_expenses": sum_negatives,
        "net_total": net_income,

        "category_breakdown": category_breakdown,

        "largest_income": largest_income,
        "largest_expense": largest_expense
    }


def main():
    transactions = [
        {"amount": 100, "category": "salary"},
        {"amount": -20, "category": "food"},
        {"amount": -50, "category": "rent"},
        {"amount": 200, "category": "salary"},
        {"amount": -10, "category": "food"},
    ]
    result = analyze_transaction(transactions)
    print(result)
if __name__ == "__main__":
    main()