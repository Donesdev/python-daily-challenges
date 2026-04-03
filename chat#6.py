def analyze_numbers(numbers):
    total_n = len(numbers)
    even_count = 0
    odd_count = 0
    even_list = []
    for n in numbers:
        even_n = n % 2 == 0
        if even_n:
            even_count += 1
            even_list.append(n)
        else:
            odd_count += 1

    return {
        "total_numbers": total_n,
        "even_count": even_count,
        "odd_count": odd_count,
        "even_numbers": even_list
    }

def main():
    numbers = [3, 6, 9, 2, 8]
    result = analyze_numbers(numbers)
    print(result)

if __name__ == "__main__":
    main()