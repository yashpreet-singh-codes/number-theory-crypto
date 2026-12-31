# number-theory-crypto
Olympiad Number Theory algorithms and educational cryptography toolkit in Python
# Olympiad Number Theory & Cryptography Toolkit

A Python command-line toolkit implementing foundational **Number Theory algorithms** (for **IOQM / ZIO** math and informatics Olympiad preparation) alongside an educational **polyalphabetic prime-shift cipher**.

## Features & Algorithms
- **Optimized Primality & Factorization (`is_prime`, `prime_factorization`):** Uses $6k \pm 1$ wheel optimization and $\mathcal{O}(\sqrt{n})$ trial division to decompose large integers into canonical prime-power form (e.g., $360 = 2^3 \times 3^2 \times 5$).
- **Sieve of Eratosthenes (`sieve_of_eratosthenes`):** Generates all prime numbers up to $N$ in $\mathcal{O}(N \log \log N)$ time with built-in execution benchmarking.
- **Euclidean GCD & LCM Engine (`gcd`, `lcm`):** Computes Greatest Common Divisors, Least Common Multiples, and coprimality checks in $\mathcal{O}(\log(\min(a, b)))$ steps.
- **Binary Modular Exponentiation (`mod_pow`):** Computes $(a^b) \bmod m$ in $\mathcal{O}(\log b)$ time without integer overflow—the mathematical backbone of modern public-key cryptography.
- **Prime-Shift Secret Message Cipher (`prime_shift_cipher`):** Encrypts and decrypts text by combining sequential prime offsets from the Sieve of Eratosthenes with a user-defined secret key over $\mathbb{Z}_{26}$.

## How to Run
1. Ensure Python 3 is installed.
2. Run the toolkit in your terminal:
   ```bash
   python crypto_toolkit.py
   ```
3. Select an option (`1–5`) from the interactive menu.

## What I Learned
- Why algorithmic complexity matters: comparing $\mathcal{O}(\sqrt{n})$ trial division against the $\mathcal{O}(N \log \log N)$ Sieve of Eratosthenes across $100,000+$ integers.
- Implementing binary exponentiation and modular arithmetic (`%`) for both Olympiad remainder problems and character-level encryption (`ord()` / `chr()`).
