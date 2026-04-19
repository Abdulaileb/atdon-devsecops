"""
The IND game can be won by exploiting ECB mode's determinism 
where ECB encrypts each 16-byte block independently, so
identical plaintext blocks always produce identical ciphertext blocks.
"""

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import random

# A naive adversary that cannot win reliably
def naive_adversary(ciphertext, m0, m1):
    return random.choice([0, 1])  # this can cause 50/50 guess

# A clever adversary that exploit ECB block determinism 
def format_messages_for_ecb():
    """
    He Choose m0 = two IDENTICAL 16-byte blocks and m1 = two DIFFERENT 16-byte blocks
    ECB has the following: m0 → two identical ciphertext blocks can be detectable
    whilst m1 → two different ciphertext blocks
    """
    m0 = b'AAAAAAAAAAAAAAAA' + b'AAAAAAAAAAAAAAAA'  # identical blocks
    m1 = b'AAAAAAAAAAAAAAAA' + b'BBBBBBBBBBBBBBBB'  # different blocks
    return m0, m1

def clever_adversary(ciphertext, m0, m1):
    block_size = 16
    # Split ciphertext into 16-byte blocks
    blocks = [ciphertext[i:i+block_size]
              for i in range(0, len(ciphertext), block_size)]
    # If first two blocks are identical → m0 was encrypted
    if blocks[0] == blocks[1]:
        return 0   # ciphertext matches m0's pattern
    else:
        return 1   # ciphertext matches m1's pattern

# show the results of the IND game with the clever adversary 
key  = get_random_bytes(16)
m0, m1 = format_messages_for_ecb()


# Simulate: challenger picks a random bit b and encrypts mb
b = random.randint(0, 1)
chosen_msg = m0 if b == 0 else m1

cipher_ecb = AES.new(key, AES.MODE_ECB)
ciphertext = cipher_ecb.encrypt(chosen_msg)

guess = clever_adversary(ciphertext, m0, m1)
print(f"Challenger encrypted m{b}, adversary guessed m{guess} → {'WIN' if guess == b else 'LOSS'}")



"""
I choose this approach, becasue under ECB mode, 
the same plaintext block always encrypts to the same ciphertext 
block regardless of position. By crafting m0 with two identical blocks, 
the adversary can detect its ciphertext pattern and always win with probability 1. 
Whilst under CBC or CTR mode, this trick fails because each block's encryption depends 
on previous blocks or a counter which illustrate why modern ciphers avoid ECB. 
"""