import hashlib
import os
import unittest

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives.asymmetric import mldsa, mlkem
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305


class Checks(unittest.TestCase):
    def test_DOC03_DOC04(self):
        self.assertEqual(hashlib.sha256(b"abc").hexdigest(),
                         "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        self.assertEqual(hashlib.sha512(b"abc").hexdigest(),
                         "ddaf35a193617abacc417349ae20413112e6fa4e89a97ea20a9eeee64b55d39a"
                         "2192992a274fc1a836ba3c23a3feebbd454d4423643ce80e2a9ac94fa54ca49f")
        self.assertEqual(hashlib.sha3_256(b"abc").hexdigest(),
                         "3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532")

    def test_DOC06(self):
        box = ChaCha20Poly1305(ChaCha20Poly1305.generate_key())
        nonce = os.urandom(12)
        data = box.encrypt(nonce, b"invoice", b"001")
        self.assertEqual(box.decrypt(nonce, data, b"001"), b"invoice")
        with self.assertRaises(InvalidTag):
            box.decrypt(nonce, data, b"002")

    def test_PQC01(self):
        key = mlkem.MLKEM768PrivateKey.generate()
        secret, ciphertext = key.public_key().encapsulate()
        self.assertTrue(secret == key.decapsulate(ciphertext))

    def test_PQC02(self):
        key = mldsa.MLDSA65PrivateKey.generate()
        signature = key.sign(b"invoice")
        key.public_key().verify(signature, b"invoice")
        with self.assertRaises(InvalidSignature):
            key.public_key().verify(signature, b"changed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
