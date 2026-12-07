# Corpus du banc d'essai cbom.fr, version 0.1

Corpus ouvert pour mesurer ce que les outils d'inventaire cryptographique (CBOM) détectent.
Licence CC BY 4.0, post-quantique.fr, cbom.fr, 6 décembre 2026.

- `python/`, `java/`, `go/`, `c/` : le même jeu d'opérations dans quatre langages
  (RSA-2048, ECDSA P-256, X25519, AES-256-GCM, SHA-256, ML-KEM-768 ; ML-DSA-65 en C).
- `config/` : nginx (TLS 1.3, X25519MLKEM768), OpenSSL (openssl.cnf), OpenSSH (mlkem768x25519-sha256).
- `certs/` : certificats et clés **de test uniquement** (RSA-2048, ECDSA P-256, ML-DSA-65), sans valeur.
- `Dockerfile` : image de test ; il ne contient aucune cryptographie (témoin négatif).

La vérité terrain est dans `../verite-terrain.json` : pour chaque fichier, les familles
d'algorithmes ou de protocoles qu'un outil devrait signaler.
