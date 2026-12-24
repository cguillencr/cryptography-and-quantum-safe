import java.security.*;
import java.security.spec.*;

class SignatureService {
    static void check(String id, KeyPair pair, Signature signer) throws Exception {
        byte[] document = {1, 2, 3};
        signer.initSign(pair.getPrivate());
        signer.update(document);
        byte[] signature = signer.sign();
        signer.initVerify(pair.getPublic());
        signer.update(document);
        if (!signer.verify(signature)) throw new SignatureException("Valid document rejected");
        signer.update(new byte[]{0});
        if (signer.verify(signature)) throw new SignatureException("Changed document accepted");
        System.out.println(id + " OK " + signer.getProvider().getName());
    }

    public static void main(String[] args) throws Exception {
        var rsa = KeyPairGenerator.getInstance("RSA");
        rsa.initialize(3072);
        var pss = Signature.getInstance("RSASSA-PSS");
        pss.setParameter(new PSSParameterSpec("SHA-256", "MGF1", MGF1ParameterSpec.SHA256, 32, 1));
        check("DOC01", rsa.generateKeyPair(), pss);
        var ec = KeyPairGenerator.getInstance("EC");
        ec.initialize(new ECGenParameterSpec("secp256r1"));
        check("DOC02", ec.generateKeyPair(), Signature.getInstance("SHA256withECDSA"));
    }
}
