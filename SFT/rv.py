from sympy import primerange
def track_primes_and_divide(n):
    primes = list(primerange(2, int(n**0.5) + 1))
    prime_factors = []

    for prime in primes:
        if n < 2:
            break
        if n % prime == 0:
            prime_factors.append(prime)
            while n % prime == 0:
                n //= prime

    if n > 1:  # If n is a prime number larger than the square root
        prime_factors.append(n)

    return prime_factors
import math

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def mod_inverse(e, phi):
    gcd, x, _ = extended_gcd(e, phi)
    if gcd != 1:
        raise Exception('Modular inverse does not exist')
    return x % phi

def calculate_private_key(e, p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    d = mod_inverse(e, phi)
    return d, n

if __name__ == "__main__":
    e = int(input("Enter the public exponent e: "))
    n = int(input("Enter the public modulo n: "))
    x = track_primes_and_divide(n)
    p=x[0]
    if len(x) == 2:
        
        q=x[1]
    else:
        q=x[0]
    private_key, n = calculate_private_key(e, p, q)

    print("Private Key (d):", private_key)
