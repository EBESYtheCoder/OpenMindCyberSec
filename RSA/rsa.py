import random

# --- STEP 1: HELPER MATH FUNCTIONS ---

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def generate_prime(start, end):
    p = random.randint(start, end)
    while not is_prime(p):
        p = random.randint(start, end)
    return p

def mod_inverse(e, phi):
    # Extended Euclidean Algorithm for modular inverse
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
    # Pick two prime numbers
    p = generate_prime(50, 100)
    q = generate_prime(50, 100)
    while p == q:
        q = generate_prime(50, 100)
        
    n = p * q
    phi = (p - 1) * (q - 1)
    
    # Choose a safe public exponent e. Prefer 65537 when possible.
    preferred_es = [65537, 257, 17, 5, 3]
    e = None
    for cand in preferred_es:
        if cand < phi and gcd(cand, phi) == 1:
            e = cand
            break

    if e is None:
        e = random.randrange(2, phi)
        while gcd(e, phi) != 1:
            e = random.randrange(2, phi)

    # Calculate private key d (retry if inverse not found)
    d = mod_inverse(e, phi)
    if d is None:
        # fallback: try finding another e
        for attempt in range(1000):
            e = random.randrange(2, phi)
            if gcd(e, phi) != 1:
                continue
            d = mod_inverse(e, phi)
            if d is not None:
                break
        else:
            raise ValueError("Failed to find modular inverse for e")

    return ((e, n), (d, n))  # (Public, Private)

def encrypt(message, public_key):
    e, n = public_key
    # Convert each char to its ASCII number and apply (m^e) % n
    cipher = [pow(ord(char), e, n) for char in message]
    return cipher

def decrypt(cipher, private_key):
    d, n = private_key
    # Apply (c^d) % n and convert back to char
    message = "".join([chr(pow(char, d, n)) for char in cipher])
    return message

# --- STEP 3: SIMULATING THE COMMUNICATION ---

def run_simulation():
    print("--- 🔐 SECURE COMMUNICATION SYSTEM 🔐 ---")
    
    # 1. Entity B generates keys and sends public key to Entity A
    print("\n[Entity B]: Generating keys...")
    public_key, private_key = generate_keys()
    print(f"Public Key (Sent to A): {public_key}")
    # Private key is kept secret and not printed in normal runs
    
    # 2. Entity A writes a message and encrypts it
    print("\n[Entity A]: Preparing secret message...")
    message = input("Enter the secret message to send: ")
    encrypted_msg = encrypt(message, public_key)
    print(f"Encrypted Data being sent: {encrypted_msg}")
    
    # 3. Entity B receives and decrypts
    print("\n[Entity B]: Data received! Decrypting...")
    decrypted_msg = decrypt(encrypted_msg, private_key)
    print(f"Final Decrypted Message: {decrypted_msg}")

if __name__ == "__main__":
    run_simulation()