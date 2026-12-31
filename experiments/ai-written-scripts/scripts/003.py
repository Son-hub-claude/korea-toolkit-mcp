# packages: cryptography
# task: encrypt and sign data
import os

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

f = Fernet(Fernet.generate_key())
token = f.encrypt(b"secret message")
print("fernet:", f.decrypt(token))

key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)
nonce = os.urandom(12)
ct = aes.encrypt(nonce, b"payload", b"header")
print("aesgcm:", aes.decrypt(nonce, ct, b"header"))

private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public = private.public_key()
message = b"sign me"
pss = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH)
signature = private.sign(message, pss, hashes.SHA256())
public.verify(signature, message, pss, hashes.SHA256())

pem = public.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo,
)
print(pem.decode())
print("signature verified,", len(signature), "bytes")
