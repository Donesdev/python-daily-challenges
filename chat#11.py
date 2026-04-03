def analyze_transactions(transactions):
    total_count = len(transactions)
    total_income = 0
    total_expenses = 0
    largest_income = None
    largest_expense = None

    for amount in transactions:
        if amount > 0:
            total_income += amount
            if largest_income is None or amount > largest_income:
                largest_income = amount
        elif amount < 0:
            total_expenses += amount
            if largest_expense is None or amount < largest_expense:
                largest_expense = amount
    net_total = total_income + total_expenses
    average = net_total / total_count  

    return {
            "total_transactions": total_count,
            "total_income": total_income,
            "total_expenses": total_expenses,
            "net_total": net_total,
            "largest_income": largest_income,
            "largest_expense": largest_expense,
            "average_transaction": average
        }
    
def main():
    transactions = [100, -20, 50, -10, 200, -5]
    result = analyze_transactions(transactions)
    print(result)
if __name__ == "__main__":
    main()