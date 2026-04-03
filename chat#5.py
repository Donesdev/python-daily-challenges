def analyze_scores(scores):
    count = len(scores)
    highest = max(scores)
    lowest = min(scores)
    average = sum(scores) / count
    return {
        "Count": count,
        "highest": highest,
        "lowest": lowest,
        "average": average
    }

def main():
    scores = [10, 5, 8, 20]
    result = analyze_scores(scores)
    print(result)

if __name__ == "__main__":
    main()