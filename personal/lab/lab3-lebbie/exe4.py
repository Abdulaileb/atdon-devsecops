from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography import x509
from cryptography.x509.oid import NameOID
import datetime


def generate_ecdsa_keypair(curve=ec.SECP256R1()) -> tuple:
    private_key = ec.generate_private_key(curve)
    return private_key, private_key.public_key()


def save_private_key(private_key, filename: str, password: bytes | None = None) -> None:
    encryption = (
        serialization.BestAvailableEncryption(password)
        if password
        else serialization.NoEncryption()
    )
    pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=encryption,
    )
    with open(filename, "wb") as f:
        f.write(pem)
    print(f"Private key saved → {filename}")


def save_public_key(public_key, filename: str) -> None:
    pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    with open(filename, "wb") as f:
        f.write(pem)
    print(f"Public key saved  → {filename}")


def generate_csr(private_key, csr_filename: str) -> x509.CertificateSigningRequest:
    """Generate a Certificate Signing Request (CSR)."""
    csr = (
        x509.CertificateSigningRequestBuilder()
        .subject_name(
            x509.Name([
                x509.NameAttribute(NameOID.COUNTRY_NAME,             "AT"),
                x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME,   "Carinthia"),
                x509.NameAttribute(NameOID.LOCALITY_NAME,            "Klagenfurt"),
                x509.NameAttribute(NameOID.ORGANIZATION_NAME,        "Alpen-Adria-Universitaet Klagenfurt"),
                x509.NameAttribute(NameOID.ORGANIZATIONAL_UNIT_NAME, "Department of Cybersecurity and AI"),
                x509.NameAttribute(NameOID.COMMON_NAME,              "Abdulai Tamba Lebbie"),
                x509.NameAttribute(NameOID.EMAIL_ADDRESS,            "a1lebbie@edu.aau.at"),
            ])
        )
        .add_extension(
            x509.SubjectAlternativeName([
                x509.RFC822Name("a1lebbie@edu.aau.at"),
            ]),
            critical=False,
        )
        .sign(private_key, hashes.SHA256())
    )

    with open(csr_filename, "wb") as f:
        f.write(csr.public_bytes(serialization.Encoding.PEM))
    print(f"CSR saved         → {csr_filename}")
    return csr


def issue_self_signed_cert(private_key, cert_filename: str,
                           valid_days: int = 365) -> x509.Certificate:
    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME,             "AT"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME,   "Carinthia"),
        x509.NameAttribute(NameOID.LOCALITY_NAME,            "Klagenfurt"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME,        "Alpen-Adria-Universitaet Klagenfurt"),
        x509.NameAttribute(NameOID.ORGANIZATIONAL_UNIT_NAME, "Department of Cybersecurity and AI"),
        x509.NameAttribute(NameOID.COMMON_NAME,              "Abdulai Tamba Lebbie"),
        x509.NameAttribute(NameOID.EMAIL_ADDRESS,            "a1lebbie@edu.aau.at"),
    ])

    cert = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(issuer)
        .public_key(private_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(datetime.datetime.utcnow())
        .not_valid_after(datetime.datetime.utcnow() + datetime.timedelta(days=valid_days))
        .add_extension(
            x509.SubjectAlternativeName([x509.RFC822Name("a1lebbie@edu.aau.at")]),
            critical=False,
        )
        .add_extension(
            x509.BasicConstraints(ca=False, path_length=None),
            critical=True,
        )
        .add_extension(
            x509.KeyUsage(
                digital_signature=True,
                content_commitment=False,
                key_encipherment=False,
                data_encipherment=False,
                key_agreement=True,
                key_cert_sign=False,
                crl_sign=False,
                encipher_only=False,
                decipher_only=False,
            ),
            critical=True,
        )
        .sign(private_key, hashes.SHA256())
    )

    with open(cert_filename, "wb") as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))
    print(f"Certificate saved → {cert_filename}")
    return cert


def print_cert_info(cert: x509.Certificate) -> None:
    print("\n── Certificate Details ──────────────────────────────")
    print(f"  Subject     : {cert.subject.rfc4514_string()}")
    print(f"  Issuer      : {cert.issuer.rfc4514_string()}")
    print(f"  Serial      : {cert.serial_number}")
    print(f"  Valid from  : {cert.not_valid_before_utc}")
    print(f"  Valid until : {cert.not_valid_after_utc}")
    print(f"  Signature   : {cert.signature_algorithm_oid}")
    pub = cert.public_key()
    if isinstance(pub, ec.EllipticCurvePublicKey):
        print(f"  Key type    : ECDSA on {pub.curve.name}")
        print(f"  Key size    : {pub.key_size} bits")


def main() -> None:
    private_key, public_key = generate_ecdsa_keypair()
    print("ECDSA P-256 key pair generated.\n")

    save_private_key(private_key, "aau_ecdsa_private.pem", password=b"aaupassword")
    save_public_key(public_key,   "aau_ecdsa_public.pem")
    generate_csr(private_key,     "aau_ecdsa_csr.pem")
    cert = issue_self_signed_cert(private_key, "aau_ecdsa_cert.pem", valid_days=365)
    print_cert_info(cert)


if __name__ == "__main__":
    main()
