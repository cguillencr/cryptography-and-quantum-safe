import unittest

try:
    import cryptography
except ModuleNotFoundError:
    cryptography = None


@unittest.skipUnless(cryptography, "Install tools-evaluations/quantum_safe/ibm/explorer/python/requirements.txt")
class SignatureTest(unittest.TestCase):
    def test_message_integrity(self):
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import padding, rsa
        from importlib import import_module
        verify_signature = import_module(
            "tools-evaluations.quantum_safe.ibm.explorer.python.signature"
        ).verify_signature

        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        signature = key.sign(b"sample", padding.PKCS1v15(), hashes.SHA256())
        self.assertTrue(verify_signature(key.public_key(), b"sample", signature))
        self.assertFalse(verify_signature(key.public_key(), b"changed", signature))
