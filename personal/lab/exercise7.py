"""
Exercise 7: The Two Bugs
Bug 1 — Wrong OTP formula
The original code: chr(ord('A') + (ord(letter) - 2*ord('A') + key) % 26) 
passes the 'key' as a character, but tries to use it as an integer which causes a TypeError at runtime. 
The correct OTP formula is c=(m+k)mod26

Bug 2 — Bad test data
the secretkey = 'hell' is a dictionary word 
we have that a real OTP key must be randomly generated, 
otherwise it is not a one-time pad at all.
"""

import string
import random
from itertools import product as iproduct

def encrypt_letter(letter, key):
    """c = (m + k) mod 26 — key is a single uppercase character."""
    return chr(ord('A') + (ord(letter) - ord('A') + ord(key) - ord('A')) % 26)

# decrypting the letter and the message
def decrypt_letter(letter, key):
    """m = (c - k) mod 26 — reverse of encrypt_letter."""
    return chr(ord('A') + (ord(letter) - ord('A') - (ord(key) - ord('A'))) % 26)

def encrypt_message(message, key):
    message, key = message.upper(), key.upper()
    if len(message) != len(key):
        print("Message and key must be of equal length.")
        return ''
    cipher = ''
    for i in range(len(message)):
        if message[i] not in '\n- ,.:\'\"':
            cipher += encrypt_letter(message[i], key[i])
        else:
            cipher += message[i]
    return cipher

def decrypt_message(ciphertext, key):
    key = key.upper()
    if len(ciphertext) != len(key):
        print("Ciphertext and key must be of equal length..")
        return ''
    plaintext = ''
    for i in range(len(ciphertext)):
        if ciphertext[i] not in '\n- ,.:\'\"':
            plaintext += decrypt_letter(ciphertext[i], key[i])
        else:
            plaintext += ciphertext[i]
    return plaintext

# ── Fixed with test data for a truly random key ──
plaintext  = 'HELLO'
secret_key = ''.join(random.choices(string.ascii_uppercase, k=len(plaintext)))

ciphertext = encrypt_message(plaintext, secret_key)
recovered  = decrypt_message(ciphertext, secret_key)

print(f"[+] Plaintext : {plaintext}")
print(f"[+] Secret Key: {secret_key}  ← randomly generated")
print(f"[+] Ciphertext: {ciphertext}")
print(f"[+] Decrypted : {recovered}")
print(f"[+] Round-trip OK: {plaintext == recovered}")




##### Exercise 7b: Observe perfect secrecy in action

def load_words():
    with open('words_alpha.txt') as f:
        return set(f.read().split())

english_words      = load_words()
three_letter_words = [w for w in english_words if len(w) == 3]

# All 26³ = 17,576 possible 3-letter keys
all_keys_3 = [''.join(k) for k in iproduct(string.ascii_lowercase, repeat=3)]

# For ciphertext "ABC", decrypt under every possible key
all_possible_pts = {decrypt_message('ABC', k.upper()).lower() for k in all_keys_3}

# Intersect with real English words
valid_pts = all_possible_pts & set(three_letter_words)

print(f"Total unique plaintexts consistent with 'ABC': {len(all_possible_pts)}")
print(f"Valid English words among them: {len(valid_pts)}")


# The Output is 2130: where every 3-letter word is equally plausible!
"""
The result is 2,130 valid English words all equally consistent with the ciphertext ABC. 
An attacker cannot eliminate a single word as the real plaintext — this is perfect secrecy in action. 
The OTP makes the ciphertext completely uninformative about which word was actually encrypted.
"""
