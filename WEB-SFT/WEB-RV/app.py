from flask import Flask, render_template, request
from sympy import primerange

app = Flask(__name__)

# Prime factorization function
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

# Extended GCD function
def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

# Modular inverse function
def mod_inverse(e, phi):
    gcd, x, _ = extended_gcd(e, phi)
    if gcd != 1:
        raise Exception('Modular inverse does not exist')
    return x % phi

# Calculate the private key function
def calculate_private_key(e, p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    d = mod_inverse(e, phi)
    return d, n

# Flask route to handle form submissions
@app.route('/', methods=['GET', 'POST'])
def index():
    private_key = None
    if request.method == 'POST':
        # Get user input values from the form
        e = int(request.form['e'])
        n = int(request.form['n'])

        # Track prime factors of n
        primes = track_primes_and_divide(n)
        p = primes[0]
        q = primes[1] if len(primes) == 2 else primes[0]

        # Calculate private key
        private_key, n = calculate_private_key(e, p, q)

        # Return the result to the template
        return render_template('index.html', private_key=private_key)

    return render_template('index.html', private_key=private_key)

if __name__ == '__main__':
    app.run(debug=True)
