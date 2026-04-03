def summarize_number(numbers):
    total_n = len(numbers)
    sum_n = sum(numbers)
    average_n = sum_n / total_n
    big_10 = []
    for n in numbers:
        if n > 10:
            big_10.append(n)
    return {
        "total_numbers": total_n,
        "sum": sum_n,
        "average": average_n,
        "greater_than_10": big_10 
    }

def main():
    numbers = [3, 12, 5, 20, 8]
    result = summarize_number(numbers)
    print(result)

if __name__ == "__main__":
    main()