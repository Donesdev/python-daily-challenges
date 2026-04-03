def log_transaction(amount):
    
    tipo = "income"
    bigt = False
    if amount > 0:
        tipo = "income"
    elif amount < 0:
        tipo = "expense"
    else:
        "neutral"
    if amount >= 100:
        bigt = True
    return {
        "amount": amount,
        "type": tipo,
        "is_large": bigt
    }



def main():
    amount = float(input("What is the transaction amount?: "))
    result = log_transaction(amount)
    print(result)

if __name__ == "__main__":
    main()