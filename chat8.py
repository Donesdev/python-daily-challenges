def analyze_sales(sales):
    total_items = len(sales)
    total_profit = 0
    loss_count = 0
    highest_profit = 0
    best_product = ""
    worst_product = ""
    profitable_items = 0
    even_count = 0
    odd_count = 0
    even_list = []
    odd_list = []
    for i in sales:
        product = i["product"]
        cost = i["cost"]
        sold_for = i["sold_for"]
        profit = sold_for - cost
        total_profit += profit
        average = total_profit / total_items
        even_n = profit % 2 == 0
        if even_n:
            even_count += 1
            even_list.append(profit)
        else:
            odd_count += 1
            odd_list.append(profit)


        if sold_for > highest_profit:
            highest_profit = profit
            best_product = product

        if sold_for < cost:
            worst_product = product
        
        if profit < 0:
            loss_count += 1

        if sold_for > cost:
            profitable_items += 1

    return {
        "total_items": total_items,
        "total_profit": total_profit,
        "most_profitable_product": best_product,
        "worst_product": worst_product,
        "loss_items": loss_count,
        "average": average,
        "profitable_items": profitable_items,
        "even_count": even_count,
        "profit_even_list": even_list,
        "ood_count": odd_count,
        "odd_list": odd_list
    }



def main():
    sales = [
        {"product": "Shoes", "cost": 25, "sold_for": 60},
        {"product": "Hat", "cost": 10, "sold_for": 18},
        {"product": "Watch", "cost": 40, "sold_for": 35},
        {"product": "Jacket", "cost": 50, "sold_for": 120},
        {"product": "Backpack", "cost": 30, "sold_for": 65}
    ]

    result = analyze_sales(sales)
    print(result)

if __name__ == "__main__":
    main()
