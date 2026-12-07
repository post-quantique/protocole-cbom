// Corpus cbom.fr v0.1 : opérations cryptographiques en Go (bibliothèque standard, Go 1.24 ou plus récent).
package main

import (
	"crypto"
	"crypto/aes"
	"crypto/cipher"
	"crypto/ecdh"
	"crypto/ecdsa"
	"crypto/elliptic"
	"crypto/mlkem"
	"crypto/rand"
	"crypto/rsa"
	"crypto/sha256"
	"fmt"
)

func signerRSA(message []byte) ([]byte, error) {
	cle, err := rsa.GenerateKey(rand.Reader, 2048)
	if err != nil {
		return nil, err
	}
	h := sha256.Sum256(message)
	return rsa.SignPSS(rand.Reader, cle, crypto.SHA256, h[:], nil)
}

func signerECDSAP256(message []byte) ([]byte, error) {
	cle, err := ecdsa.GenerateKey(elliptic.P256(), rand.Reader)
	if err != nil {
		return nil, err
	}
	h := sha256.Sum256(message)
	return ecdsa.SignASN1(rand.Reader, cle, h[:])
}

func echangeX25519() ([]byte, error) {
	a, err := ecdh.X25519().GenerateKey(rand.Reader)
	if err != nil {
		return nil, err
	}
	b, err := ecdh.X25519().GenerateKey(rand.Reader)
	if err != nil {
		return nil, err
	}
	return a.ECDH(b.PublicKey())
}

func chiffrerAESGCM(donnees []byte) ([]byte, error) {
	cle := make([]byte, 32)
	if _, err := rand.Read(cle); err != nil {
		return nil, err
	}
	bloc, err := aes.NewCipher(cle)
	if err != nil {
		return nil, err
	}
	gcm, err := cipher.NewGCM(bloc)
	if err != nil {
		return nil, err
	}
	nonce := make([]byte, gcm.NonceSize())
	if _, err := rand.Read(nonce); err != nil {
		return nil, err
	}
	return gcm.Seal(nil, nonce, donnees, nil), nil
}

func encapsulerMLKEM() ([]byte, error) {
	dk, err := mlkem.GenerateKey768()
	if err != nil {
		return nil, err
	}
	secret, chiffre := dk.EncapsulationKey().Encapsulate()
	recu, err := dk.Decapsulate(chiffre)
	if err != nil {
		return nil, err
	}
	_ = secret
	return recu, nil
}

func main() {
	msg := []byte("corpus cbom.fr")
	if _, err := signerRSA(msg); err != nil {
		panic(err)
	}
	if _, err := signerECDSAP256(msg); err != nil {
		panic(err)
	}
	if _, err := echangeX25519(); err != nil {
		panic(err)
	}
	if _, err := chiffrerAESGCM(msg); err != nil {
		panic(err)
	}
	if _, err := encapsulerMLKEM(); err != nil {
		panic(err)
	}
	fmt.Println("ok")
}
