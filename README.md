# Protocole ouvert de contre-expertise d'inventaire cryptographique (CBOM)

Version 0.1 — 6 décembre 2026 — licence CC BY 4.0 — publié par [post-quantique.fr](https://post-quantique.fr/) sur [cbom.fr](https://cbom.fr/protocole).

Un **CBOM (Cryptography Bill of Materials, inventaire cryptographique)** recense les algorithmes, clés, certificats et protocoles d'un système d'information. C'est le point de départ de toute migration post-quantique. Ce protocole décrit comment **vérifier, de façon indépendante et reproductible, qu'un CBOM est exact et complet**, qu'il vienne d'une équipe interne, d'un prestataire, d'un outil ou d'un agent d'IA.

## En bref

- **Deux principes** : pas de preuve brute, pas d'entrée ; pas de tirage reproductible, pas de conclusion.
- **Deux tests** : l'exactitude (de l'inventaire vers les preuves) et l'exhaustivité (d'une collecte indépendante et de cas témoins vers l'inventaire).
- **Taille d'échantillon** : 59 occurrences tirées par strate, sans aucun écart, permettent de conclure avec 95 % de confiance que le taux d'erreur est inférieur à 5 %.
- **Livrable** : un rapport signé (signature hybride Ed25519 + ML-DSA-65), avec un avis en trois niveaux, les écarts prouvés et les empreintes du CBOM et des preuves.
- **Limites** : ni certification, ni qualification ANSSI, ni garantie d'exhaustivité.

## Contenu du dépôt

| Chemin | Contenu |
|---|---|
| [`protocole/protocole-cbom-v0.1.md`](protocole/protocole-cbom-v0.1.md) | le protocole (Markdown) ; version PDF à côté |
| [`modeles/`](modeles/) | modèle de rapport de contre-expertise, questionnaire fournisseur (Markdown et CSV) |
| [`exemples/`](exemples/) | CBOM d'exemple CycloneDX 1.6 (JSON, XML) et 1.7 (JSON), script de contrôle `verifier_cbom.py`, rapport d'exemple signé (données fictives) |
| [`cles/`](cles/) | clés publiques de signature des rapports (Ed25519, ML-DSA-65) |
| [`banc-essai/`](banc-essai/) | banc d'essai des outils CBOM : corpus en Python, Java, Go et C, vérité terrain, résultats bruts, script d'évaluation |

## Contrôler un CBOM

```bash
python3 exemples/verifier_cbom.py mon-cbom.json --schemas schemas/ --manifeste preuves.sha256
```

Code retour 0 si aucun écart bloquant. La validation de schéma utilise les schémas officiels CycloneDX (https://github.com/CycloneDX/specification/tree/master/schema) si le paquet Python `jsonschema` est installé. Un validateur dans le navigateur, sans envoi de données, est en ligne : https://cbom.fr/validateur.

## Vérifier le rapport signé d'exemple

Avec OpenSSL 3.5 ou plus récent (ML-DSA) :

```bash
cd exemples
openssl pkeyutl -verify -rawin -pubin -inkey ../cles/cbom-fr-rapports-ed25519.pub.pem \
  -in rapport-contre-expertise-exemple-sa.pdf -sigfile rapport-contre-expertise-exemple-sa.pdf.ed25519.sig
openssl pkeyutl -verify -rawin -pubin -inkey ../cles/cbom-fr-rapports-ml-dsa-65.pub.pem \
  -in rapport-contre-expertise-exemple-sa.pdf -sigfile rapport-contre-expertise-exemple-sa.pdf.ml-dsa-65.sig
```

Les deux commandes doivent afficher « Signature Verified Successfully ». Empreintes des clés : https://cbom.fr/verifier.

## Banc d'essai des outils CBOM

Le même jeu d'opérations cryptographiques (RSA-2048, ECDSA P-256, X25519, AES-256-GCM, SHA-256, ML-KEM-768, ML-DSA-65) est écrit en quatre langages, avec des configurations nginx, OpenSSL et OpenSSH et un témoin négatif. `verite-terrain.json` dit ce qu'un outil devrait signaler ; `evaluer.py` recalcule les scores à partir des sorties brutes de `resultats/`. Outils mesurés en v0.1 : sonar-cryptography 1.6.1, CBOMkit-theia 1.1.2, Semgrep 1.188.0 (règles communautaires), pqcscan 0.8.0. Résultats commentés : https://cbom.fr/outils/benchmark.

```bash
cd banc-essai && python3 -I evaluer.py   # écrit resultats-v0.1.json
```

Les clés de `banc-essai/corpus/certs/` sont des **clés de test sans valeur**, générées pour le corpus. Les éditeurs qui souhaitent être mesurés peuvent exécuter le corpus et publier leurs sorties brutes (issue ou pull request bienvenue).

## Contribuer

Le protocole est un projet ouvert, soumis à commentaires : ouvrez une *issue* ou écrivez à contact@post-quantique.fr. Les modifications sont versionnées (v0.1 → v0.2…) et datées.

## Licence et citation

Protocole, modèles, exemples, corpus, résultats et scripts : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) (texte complet : [LICENSE](LICENSE)). Citer :

> post-quantique.fr, « Protocole ouvert de contre-expertise d'inventaire cryptographique (CBOM) », version 0.1, cbom.fr, 6 décembre 2026. Licence CC BY 4.0.

## À propos

Maintenu par [post-quantique.fr](https://post-quantique.fr/) — diagnostic, inventaire cryptographique (CBOM) et migration post-quantique. Contre-expertise signée selon ce protocole : https://post-quantique.fr/offres/contre-expertise-cbom/. Contact : contact@post-quantique.fr.

## English summary

An open, reproducible protocol (CC BY 4.0, in French) for independently verifying a Cryptography Bill of Materials (CBOM, CycloneDX 1.6/1.7): evidence requirements, stratified sampling (59 findings with zero errors → error rate below 5 % at 95 % confidence), classification grid and a hybrid-signed report (Ed25519 + ML-DSA-65). Includes report templates, CycloneDX examples, a CBOM checker script and a benchmark corpus for CBOM tools (Python, Java, Go, C) with ground truth and raw results.
