import java.security.*;
class Firma {
    static boolean verificar(PublicKey key, byte[] msg, byte[] signature)
            throws GeneralSecurityException {
        Signature verifier = Signature.getInstance("SHA256withRSA");
        verifier.initVerify(key);
        verifier.update(msg);
        return verifier.verify(signature);
    }
}
