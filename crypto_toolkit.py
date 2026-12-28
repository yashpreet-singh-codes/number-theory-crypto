import math

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    # Only check factors up to sqrt(n) using 6k ± 1 optimization
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def prime_factorization(n):
    if n <= 1:
        return {}
    factors = {}
    # Count factors of 2
    while n % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        n //= 2
    # Check odd factors up to sqrt(n)
    d = 3
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 2
    # If remaining n is > 1, it is a prime factor itself
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors

def format_factors(factors):
    if not factors:
        return "None (number must be > 1)"
    return " × ".join(f"{p}^{exp}" if exp > 1 else f"{p}" for p, exp in factors.items())

if __name__ == "__main__":
    print("--- Olympiad Number Theory & Crypto Toolkit ---")
    num = int(input("Enter a positive integer to analyze: "))
    print(f"Is {num} prime? -> {'Yes' if is_prime(num) else 'No'}")
    factors = prime_factorization(num)
    print(f"Prime Factorization -> {format_factors(factors)}")
