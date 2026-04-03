def describe_number(n):
    is_positive = n > 0
    is_even = n % 2 == 0
    is_zero = n == 0
    sign = "negative"
    if n > 0:
        sign = "positive"
    elif n == 0:
        sign = "zero"
    else:
        sign = "negative"
    return {
        "value": n,
        "is_positive": is_positive,
        "is_even": is_even,
        "is_zero": is_zero,
        "sign": sign
    }

def main():
    n = int(input("Please Enter a number: "))
    result = describe_number(n)
    print(result)
if __name__ == "__main__":
    main()