def get_number(prompt):
    n = input(prompt)
    try:
        nn = int(n)
        return nn
    except ValueError:
        print("Invalid, Try again")

def analyze_number(n):
    threshold = 10
    if n % 2 == 0:
        is_even = True
    else:
        is_even = False
    if 0 < n < threshold:
        return {'value':n, 'classification':'Small', 'sign':'negative', 'is_even': is_even, 'threshold':threshold}
    if n == threshold:
        return {'value':n, 'classification':'Equal', 'sign':'positive', 'is_even': is_even, 'threshold':threshold}
    elif n > threshold:
        return {'value':n, 'classification':'Big', 'sign':'positive','is_even': is_even, 'threshold':threshold}
    else:
        print("Something went wrong!")
def main():
    n = get_number("Type in a number: ")
    result = analyze_number(n)
    print([f"Value: {result['value']}, Classification: {result['classification']}, Sign: {result['sign']}, Even: {result['is_even']}, threshold: {result['threshold']}"])
if __name__ == "__main__":
    main()