def analyze_transaction(transactions):
    total_transaction = len(transactions)
    total_income = 0
    total_expenses = 0
    large_amount = 0
    for amount in transactions:
        if amount > 0:
            total_income += amount
        elif amount < 0:
            total_expenses += amount
        if amount >= 100:
            large_amount += 1
    net_total = total_income + total_expenses
    average = net_total / total_transaction
    return {
            "total_transactions": total_transaction,
            "total_income": total_income,
            "total_expenses": total_expenses,
            "large_amount": large_amount,
            "average": average
        }

def main():
    transactions = [10, 20, -10, 50, 60]
    result = analyze_transaction(transactions)
    print(result)
if __name__ == "__main__":
    main()