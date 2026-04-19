from cryptography.hazmat.primitives.asymmetric import dh, ec
from cryptography.hazmat.primitives.asymmetric.dh import (
    DHPrivateKey, DHPublicKey, DHParameters,
)
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidSignature
import os


def get_dh_parameters() -> DHParameters:
    return dh.generate_parameters(generator=2, key_size=512)


def dh_keygen(params: DHParameters) -> tuple[DHPrivateKey, DHPublicKey]:
    priv = params.generate_private_key()
    return priv, priv.public_key()


def derive_shared_key(private_key: DHPrivateKey,
                      peer_public_key: DHPublicKey,
                      label: bytes = b"DH-KEY") -> bytes:
    raw_secret = private_key.exchange(peer_public_key)
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=label,
    ).derive(raw_secret)


def public_key_bytes(pub: DHPublicKey) -> bytes:
    return pub.public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )


# PART A
def plain_dh_demo(params: DHParameters) -> None:
    print("=" * 60)
    print("PART A: Plain Diffie-Hellman Key Agreement")
    print("=" * 60)

    alice_priv, alice_pub = dh_keygen(params)
    bob_priv,   bob_pub   = dh_keygen(params)

    alice_key = derive_shared_key(alice_priv, bob_pub,   label=b"alice")
    bob_key   = derive_shared_key(bob_priv,   alice_pub, label=b"alice")

    print(f"Alice shared key : {alice_key.hex()[:32]}...")
    print(f"Bob   shared key : {bob_key.hex()[:32]}...")
    print(f"Keys match       : {alice_key == bob_key}\n")


# ─── PART B:

def mitm_attack_demo(params: DHParameters) -> None:
    print("=" * 60)
    print("PART B: Man-in-the-Middle Attack on Plain DH")
    print("=" * 60)
    print("Scenario: Alice and Bob want to agree a key.")
    print("Eve intercepts all messages and substitutes her own public keys.\n")

    alice_priv, alice_pub = dh_keygen(params)
    bob_priv,   bob_pub   = dh_keygen(params)


    eve_priv_a, eve_pub_a = dh_keygen(params)   
    eve_priv_b, eve_pub_b = dh_keygen(params)  

    alice_shared = derive_shared_key(alice_priv, eve_pub_b, label=b"session")
    bob_shared   = derive_shared_key(bob_priv,   eve_pub_a, label=b"session")

    eve_key_with_alice = derive_shared_key(eve_priv_b, alice_pub, label=b"session")
    eve_key_with_bob   = derive_shared_key(eve_priv_a, bob_pub,   label=b"session")

    print(f"Alice's key      : {alice_shared.hex()[:32]}...")
    print(f"Eve↔Alice key    : {eve_key_with_alice.hex()[:32]}...")
    print(f"Eve can read Alice's messages : {alice_shared == eve_key_with_alice}")
    print()
    print(f"Bob's key        : {bob_shared.hex()[:32]}...")
    print(f"Eve↔Bob key      : {eve_key_with_bob.hex()[:32]}...")
    print(f"Eve can read Bob's messages   : {bob_shared == eve_key_with_bob}")
    print()

    nonce      = os.urandom(12)
    ciphertext = AESGCM(alice_shared).encrypt(nonce, b"Transfer 1000 EUR to Bob", None)
    intercepted = AESGCM(eve_key_with_alice).decrypt(nonce, ciphertext, None)
    tampered    = b"Transfer 9999 EUR to Eve"
    forwarded   = AESGCM(bob_shared).encrypt(nonce, tampered, None)
    bob_sees    = AESGCM(bob_shared).decrypt(nonce, forwarded, None)

    print(f"Alice sends      : 'Transfer 1000 EUR to Bob'")
    print(f"Eve intercepts   : '{intercepted.decode()}'")
    print(f"Eve tampers      : '{tampered.decode()}'")
    print(f"Bob receives     : '{bob_sees.decode()}'")
    print(f"Alice and Bob share the same key: {alice_shared == bob_shared}  ← they don't!\n")


# ─── PART C: 
def ecdsa_sign(private_key: ec.EllipticCurvePrivateKey, data: bytes) -> bytes:
    return private_key.sign(data, ec.ECDSA(hashes.SHA256()))


def ecdsa_verify(public_key: ec.EllipticCurvePublicKey,
                 signature: bytes, data: bytes) -> bool:
    try:
        public_key.verify(signature, data, ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False


def sts_protocol_demo(params: DHParameters) -> None:
    print("=" * 60)
    print("PART C: STS Protocol — MITM Prevention via Signatures")
    print("=" * 60)

    alice_id_priv = ec.generate_private_key(ec.SECP256R1())
    alice_id_pub  = alice_id_priv.public_key()
    bob_id_priv   = ec.generate_private_key(ec.SECP256R1())
    bob_id_pub    = bob_id_priv.public_key()

    alice_priv, alice_pub = dh_keygen(params)
    bob_priv,   bob_pub   = dh_keygen(params)
    alice_pub_bytes = public_key_bytes(alice_pub)
    bob_pub_bytes   = public_key_bytes(bob_pub)

    alice_key = derive_shared_key(alice_priv, bob_pub,   label=b"sts-session")
    bob_key   = derive_shared_key(bob_priv,   alice_pub, label=b"sts-session")
    assert alice_key == bob_key

    alice_sig     = ecdsa_sign(alice_id_priv, alice_pub_bytes)
    nonce_a       = os.urandom(12)
    alice_sig_enc = AESGCM(alice_key).encrypt(nonce_a, alice_sig, None)

    bob_sig       = ecdsa_sign(bob_id_priv, bob_pub_bytes)
    nonce_b       = os.urandom(12)
    bob_sig_enc   = AESGCM(bob_key).encrypt(nonce_b, bob_sig, None)

    alice_sig_recv   = AESGCM(bob_key).decrypt(nonce_a, alice_sig_enc, None)
    bob_trusts_alice = ecdsa_verify(alice_id_pub, alice_sig_recv, alice_pub_bytes)

    bob_sig_recv     = AESGCM(alice_key).decrypt(nonce_b, bob_sig_enc, None)
    alice_trusts_bob = ecdsa_verify(bob_id_pub, bob_sig_recv, bob_pub_bytes)

    print(f"Bob   verified Alice's identity : {bob_trusts_alice}")
    print(f"Alice verified Bob's identity   : {alice_trusts_bob}")
    print(f"Shared keys match               : {alice_key == bob_key}\n")

    # Show MITM attempt now fails
    print("── MITM attempt by Eve")


def main() -> None:
    print("Generating DH parameters (may take a moment)...")
    params = get_dh_parameters()
    print("DH parameters ready.\n")

    plain_dh_demo(params)
    mitm_attack_demo(params)
    sts_protocol_demo(params)


if __name__ == "__main__":
    main()
