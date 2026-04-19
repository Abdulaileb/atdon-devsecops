from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os


def generate_rsa_keypair(key_size: int = 2048) -> tuple:
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=key_size,
    )
    return private_key, private_key.public_key()


def oaep_padding() -> padding.OAEP:
    return padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None,
    )


# ── RSA-OAEP multi-block encryption ───────────────────────────────────

MAX_BLOCK_SIZE = 190  # bytes


def rsa_oaep_encrypt_multiblock(public_key, message: bytes) -> list[bytes]:
    """Encrypt an arbitrary-length message as multiple RSA-OAEP blocks."""
    blocks: list[bytes] = []
    for i in range(0, len(message), MAX_BLOCK_SIZE):
        chunk = message[i : i + MAX_BLOCK_SIZE]
        ciphertext = public_key.encrypt(chunk, oaep_padding())
        blocks.append(ciphertext)
    return blocks


def rsa_oaep_decrypt_multiblock(private_key, blocks: list[bytes]) -> bytes:
    """Decrypt a list of RSA-OAEP ciphertext blocks back into plaintext."""
    plaintext = b""
    for block in blocks:
        plaintext += private_key.decrypt(block, oaep_padding())
    return plaintext


# ── Hybrid Encryption (KEM + DEM) ────────────────────────────────────
def hybrid_encrypt(public_key, message: bytes) -> tuple[bytes, bytes, bytes]:
    aes_key = os.urandom(32)   
    nonce   = os.urandom(12)          

    encrypted_aes_key = public_key.encrypt(aes_key, oaep_padding())
    ciphertext = AESGCM(aes_key).encrypt(nonce, message, None)

    return encrypted_aes_key, nonce, ciphertext


def hybrid_decrypt(private_key, encrypted_aes_key: bytes,
                   nonce: bytes, ciphertext: bytes) -> bytes:
    aes_key   = private_key.decrypt(encrypted_aes_key, oaep_padding())
    plaintext = AESGCM(aes_key).decrypt(nonce, ciphertext, None)
    return plaintext


def main() -> None:
    private_key, public_key = generate_rsa_keypair()
    print("RSA 2048-bit key pair generated.\n")

    # Part A
    long_message = (b"AAU Cybersecurity Lab - RSA OAEP Demo. " * 10)
    blocks = rsa_oaep_encrypt_multiblock(public_key, long_message)
    recovered = rsa_oaep_decrypt_multiblock(private_key, blocks)

    print(f"[Part A] Original  ({len(long_message)} bytes): {long_message[:40]}...")
    print(f"[Part A] Encrypted into {len(blocks)} RSA-OAEP blocks")
    print(f"[Part A] Decrypted ({len(recovered)} bytes): {recovered[:40]}...")
    print(f"[Part A] Match: {long_message == recovered}\n")

    # Part B
    big_message = b"Secret log data from AfricAnalyzer. " * 1000
    enc_key, nonce, ct = hybrid_encrypt(public_key, big_message)
    decrypted = hybrid_decrypt(private_key, enc_key, nonce, ct)

    print(f"[Part B] Original  ({len(big_message):,} bytes)")
    print(f"[Part B] Encrypted AES key size : {len(enc_key)} bytes (RSA-OAEP)")
    print(f"[Part B] AES-GCM ciphertext size: {len(ct):,} bytes")
    print(f"[Part B] Decrypted ({len(decrypted):,} bytes)")
    print(f"[Part B] Match: {big_message == decrypted}")


if __name__ == "__main__":
    main()
