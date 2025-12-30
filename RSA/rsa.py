"""
RSA Secure Communication Project.
This script allows user input to demonstrate real-time encryption.
"""

import random

# --- STEP 1: HELPER MATH FUNCTIONS ---

def gcd(a, b):
    """Calculate the Greatest Common Divisor."""
    while b:
        a, b = b, a % b
    return a

def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def generate_prime(start, end):
    """Generate a random prime number in a range."""
    p = random.randint(start, end)
    while not is_prime(p):
        p = random.randint(start, end)
    return p

def mod_inverse(e, phi):
    """Calculate the modular multiplicative inverse."""
    def egcd(a, b):
        if b == 0:
            return (1, 0, a)
        x, y, g = egcd(b, a % b)
        return (y, x - (a // b) * y, g)

    x, y, g = egcd(e, phi)
    if g != 1:
        return None
    return x % phi

# --- STEP 2: RSA CORE LOGIC ---

def generate_keys():
    """Generate public and private key pairs."""
    # Using small primes for demonstration; larger primes are used in real RSA
    p = generate_prime(100, 200)
    q = generate_prime(100, 200)
    while p == q:
        q = generate_prime(100, 200)
        
    n = p * q
    phi = (p - 1) * (q - 1)
    
    e = 65537  # Common public exponent
    if gcd(e, phi) != 1:
        e = random.randrange(1, phi)
        while gcd(e, phi) != 1:
            e = random.randrange(1, phi)
        
    d = mod_inverse(e, phi)
    return ((e, n), (d, n))

def encrypt(message, public_key):
    """Encrypt a string message using the public key."""
    e, n = public_key
    cipher = [pow(ord(char), e, n) for char in message]
    return cipher

def decrypt(cipher, private_key):
    """Decrypt a list of integers back to a string using the private key."""
    d, n = private_key
    message = "".join([chr(pow(char, d, n)) for char in cipher])
    return message

# --- STEP 3: INTERACTIVE SIMULATION ---

if __name__ == "__main__":
    print("--- 🔐 RSA SECURE MESSAGING SIMULATOR 🔐 ---")
    
    # 1. Setup
    pub_key, priv_key = generate_keys()
    print(f"\n[SYSTEM] Keys generated.")
    print(f"Public Key (e, n): {pub_key}")
    
    # 2. User Input
    user_message = input("\n[ENTITY A] Type your secret message: ")
    
    # 3. Encryption
    encrypted = encrypt(user_message, pub_key)
    print(f"\n[TRANSIT] Encrypted message being sent:")
    print(encrypted)
    
    # 4. Decryption
    print("\n[ENTITY B] Received message. Decrypting...")
    decrypted = decrypt(encrypted, priv_key)
    print(f"Decrypted Message: {decrypted}")
    
    print("\n--- 🛡️ COMMUNICATION SECURE ---")