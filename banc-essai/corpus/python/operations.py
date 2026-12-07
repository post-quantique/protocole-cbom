"""Corpus cbom.fr v0.1 : opérations cryptographiques en Python (pyca/cryptography, liboqs-python)."""
import hashlib
import os

import oqs  # liboqs-python
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, padding, rsa, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def signer_rsa(message: bytes) -> bytes:
    cle = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return cle.sign(message, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                    hashes.SHA256())


def signer_ecdsa_p256(message: bytes) -> bytes:
    cle = ec.generate_private_key(ec.SECP256R1())
    return cle.sign(message, ec.ECDSA(hashes.SHA256()))


def echange_x25519() -> bytes:
    a = x25519.X25519PrivateKey.generate()
    b = x25519.X25519PrivateKey.generate()
    return a.exchange(b.public_key())


def chiffrer_aes_gcm(donnees: bytes) -> bytes:
    cle = AESGCM.generate_key(bit_length=256)
    return AESGCM(cle).encrypt(os.urandom(12), donnees, None)


def empreinte(donnees: bytes) -> str:
    return hashlib.sha256(donnees).hexdigest()


def encapsuler_ml_kem() -> bytes:
    with oqs.KeyEncapsulation("ML-KEM-768") as destinataire:
        publique = destinataire.generate_keypair()
        with oqs.KeyEncapsulation("ML-KEM-768") as emetteur:
            chiffre, secret = emetteur.encap_secret(publique)
        return destinataire.decap_secret(chiffre)
