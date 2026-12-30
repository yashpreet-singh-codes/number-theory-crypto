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
import math
import time

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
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
    while n % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors

def format_factors(factors):
    if not factors:
        return "None (number must be > 1)"
    return " × ".join(f"{p}^{exp}" if exp > 1 else f"{p}" for p, exp in factors.items())

def sieve_of_eratosthenes(limit):
    if limit < 2:
        return []
    is_prime_arr = [True] * (limit + 1)
    is_prime_arr[0] = is_prime_arr[1] = False

    p = 2
    while p * p <= limit:
        if is_prime_arr[p]:
            # Mark all multiples of p starting from p^2 as False
            for multiple in range(p * p, limit + 1, p):
                is_prime_arr[multiple] = False
        p += 1

    return [num for num, prime in enumerate(is_prime_arr) if prime]
def gcd(a, b):
    # Euclid's Algorithm: repeatedly replace (a, b) with (b, a % b)
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

def mod_pow(base, exp, mod):
    # Fast Binary Modular Exponentiation: computes (base^exp) % mod
    if mod == 1:
        return 0
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp //= 2
        base = (base * base) % mod
    return result
def prime_shift_cipher(text, secret_key, decrypt=False):
    # Generate enough prime numbers to shift every character uniquely
    primes = sieve_of_eratosthenes(max(100, len(text) * 15))
    result = []
    letter_index = 0

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Combine the prime at this position with the user's secret key
            shift = (primes[letter_index % len(primes)] + secret_key) % 26
            if decrypt:
                shift = -shift
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
            letter_index += 1
        else:
            # Keep spaces, numbers, and punctuation unchanged
            result.append(char)

    return "".join(result)

if __name__ == "__main__":
    print("--- Olympiad Number Theory & Crypto Toolkit ---")
    print("1. Prime Factorization & Check")
    print("2. Sieve of Eratosthenes (Generate Primes)")
    print("3. Euclid's GCD & LCM Calculator")
    print("4. Modular Exponentiation (a^b mod m)")
    print("5. Prime-Shift Secret Message Cipher (Encrypt / Decrypt)")
    choice = input("Choose an option (1-5): ").strip()

    if choice == "1":
        num = int(input("\nEnter a positive integer to analyze: "))
        print(f"Is {num} prime? -> {'Yes' if is_prime(num) else 'No'}")
        factors = prime_factorization(num)
        print(f"Prime Factorization -> {format_factors(factors)}")

    elif choice == "2":
        limit = int(input("\nFind all primes up to (e.g., 100000): "))
        start = time.time()
        primes = sieve_of_eratosthenes(limit)
        elapsed_ms = (time.time() - start) * 1000
        print(f"Found {len(primes)} primes up to {limit} in {elapsed_ms:.2f} ms!")
        print(f"First 10 primes: {primes[:10]}")
        print(f"Largest prime <= {limit}: {primes[-1] if primes else 'None'}")

    elif choice == "3":
        x = int(input("\nEnter first integer: "))
        y = int(input("Enter second integer: "))
        print(f"GCD({x}, {y}) = {gcd(x, y)}")
        print(f"LCM({x}, {y}) = {lcm(x, y)}")
        print(f"Are they coprime? -> {'Yes' if gcd(x, y) == 1 else 'No'}")

    elif choice == "4":
        b = int(input("\nEnter base (a): "))
        e = int(input("Enter exponent (b): "))
        m = int(input("Enter modulus (m): "))
        print(f"({b}^{e}) mod {m} = {mod_pow(b, e, m)}")

    elif choice == "5":
        mode = input("\nType 'E' to Encrypt or 'D' to Decrypt: ").strip().upper()
        message = input("Enter your message: ")
        key = int(input("Enter a numeric secret key (e.g., 17): "))
        if mode == "E":
            print(f"Encrypted Message -> {prime_shift_cipher(message, key, decrypt=False)}")
        elif mode == "D":
            print(f"Decrypted Message -> {prime_shift_cipher(message, key, decrypt=True)}")
        else:
            print("Invalid mode. Choose E or D.")
