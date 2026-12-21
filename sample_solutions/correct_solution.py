
def predict(numbers):
    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


values = [10, 20, 30, 40, 50]
result = predict(values)

print(result)
