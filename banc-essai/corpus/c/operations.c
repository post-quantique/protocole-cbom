/* Corpus cbom.fr v0.1 : opérations cryptographiques en C (API EVP d'OpenSSL 3.5). */
#include <openssl/evp.h>
#include <openssl/rand.h>
#include <stdio.h>
#include <string.h>

static int signer(EVP_PKEY *cle, const EVP_MD *md, const unsigned char *msg, size_t len)
{
    unsigned char sig[8192];
    size_t siglen = sizeof(sig);
    EVP_MD_CTX *ctx = EVP_MD_CTX_new();
    int ok = ctx != NULL && EVP_DigestSignInit(ctx, NULL, md, NULL, cle) == 1
             && EVP_DigestSign(ctx, sig, &siglen, msg, len) == 1;
    EVP_MD_CTX_free(ctx);
    return ok;
}

int main(void)
{
    const unsigned char msg[] = "corpus cbom.fr";
    size_t len = sizeof(msg) - 1;

    EVP_PKEY *rsa = EVP_PKEY_Q_keygen(NULL, NULL, "RSA", (size_t)2048);
    EVP_PKEY *p256 = EVP_PKEY_Q_keygen(NULL, NULL, "EC", "P-256");
    EVP_PKEY *x25519 = EVP_PKEY_Q_keygen(NULL, NULL, "X25519");
    EVP_PKEY *mlkem = EVP_PKEY_Q_keygen(NULL, NULL, "ML-KEM-768");
    EVP_PKEY *mldsa = EVP_PKEY_Q_keygen(NULL, NULL, "ML-DSA-65");
    if (!rsa || !p256 || !x25519 || !mlkem || !mldsa)
        return 1;

    int ok = signer(rsa, EVP_sha256(), msg, len) && signer(p256, EVP_sha256(), msg, len)
             && signer(mldsa, NULL, msg, len);

    /* AES-256-GCM */
    unsigned char cle[32], iv[12], out[64], tag[16];
    int outl = 0;
    RAND_bytes(cle, sizeof(cle));
    RAND_bytes(iv, sizeof(iv));
    EVP_CIPHER_CTX *c = EVP_CIPHER_CTX_new();
    ok = ok && EVP_EncryptInit_ex(c, EVP_aes_256_gcm(), NULL, cle, iv) == 1
         && EVP_EncryptUpdate(c, out, &outl, msg, (int)len) == 1
         && EVP_EncryptFinal_ex(c, out + outl, &outl) == 1
         && EVP_CIPHER_CTX_ctrl(c, EVP_CTRL_GCM_GET_TAG, 16, tag) == 1;
    EVP_CIPHER_CTX_free(c);

    /* ML-KEM-768 : encapsulation */
    unsigned char ct[2048], ss[64];
    size_t ctlen = sizeof(ct), sslen = sizeof(ss);
    EVP_PKEY_CTX *kctx = EVP_PKEY_CTX_new_from_pkey(NULL, mlkem, NULL);
    ok = ok && kctx && EVP_PKEY_encapsulate_init(kctx, NULL) == 1
         && EVP_PKEY_encapsulate(kctx, ct, &ctlen, ss, &sslen) == 1;
    EVP_PKEY_CTX_free(kctx);

    EVP_PKEY_free(rsa);
    EVP_PKEY_free(p256);
    EVP_PKEY_free(x25519);
    EVP_PKEY_free(mlkem);
    EVP_PKEY_free(mldsa);
    puts(ok ? "ok" : "échec");
    return ok ? 0 : 1;
}
