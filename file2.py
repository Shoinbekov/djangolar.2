def fibonacci(n):
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

for i, num in enumerate(fibonacci(50), start=1):
    print (f"Fibonacci {i}: {num}")