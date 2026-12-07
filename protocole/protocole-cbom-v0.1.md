---
title: "Protocole ouvert de contre-expertise d'inventaire cryptographique (CBOM)"
version: "0.1"
date: 2026-12-06
author: post-quantique.fr
license: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/deed.fr)
source: https://cbom.fr/protocole
lang: fr
---

> Citation : post-quantique.fr, « Protocole ouvert de contre-expertise d'inventaire cryptographique (CBOM) », version 0.1, cbom.fr, 6 décembre 2026. Licence CC BY 4.0.
> Contre-expertise signée réalisée par l'auteur : https://post-quantique.fr/offres/contre-expertise-cbom/

Protocole · version 0.1

# Protocole ouvert de contre-expertise d’inventaire cryptographique (CBOM)

Par [post-quantique.fr](https://cbom.fr/a-propos)·Mis à jour le 6 décembre 2026

**Version** : v0.1 publiée le 6 décembre 2026

**Statut** : Projet ouvert, soumis à commentaires

**Licence** : [Creative Commons CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr)

**Auteur** : post-quantique.fr

**Télécharger** : [Markdown](https://cbom.fr/protocole-cbom-v0.1.md)[PDF](https://cbom.fr/protocole-cbom-v0.1.pdf)[Modèle de rapport](https://cbom.fr/modeles/rapport-contre-expertise-cbom-v0.1.md)

Ce protocole décrit comment vérifier, de façon indépendante et reproductible, qu’un inventaire cryptographique (CBOM) est exact et complet. Il fixe le périmètre, les sources à collecter, les champs CycloneDX minimaux, les exigences de preuve, la méthode de sondage, la grille de classification, la priorisation et le modèle de rapport signé. Il est publié sous licence CC BY 4.0 : chacun peut l’appliquer, l’adapter et le citer.

> **En bref**
>
> - **Objet** : contre-vérifier un [CBOM](https://cbom.fr/glossaire/#cbom) produit par d’autres, qu’il vienne d’une équipe interne, d’un prestataire, d’un outil ou d’un agent d’IA.
> - **Deux principes** : pas de [preuve brute](https://cbom.fr/glossaire/#preuve-brute), pas d’entrée ; pas de tirage reproductible, pas de conclusion.
> - **Deux tests** : l’[exactitude](https://cbom.fr/glossaire/#exactitude) (de l’inventaire vers les preuves) et l’[exhaustivité](https://cbom.fr/glossaire/#exhaustivite) (d’une collecte indépendante et de [cas témoins](https://cbom.fr/glossaire/#cas-temoin) vers l’inventaire).
> - **Taille d’échantillon** : 59 occurrences tirées par [strate](https://cbom.fr/glossaire/#strate), sans aucun écart, permettent de conclure avec 95 % de confiance que le taux d’erreur est inférieur à 5 %.
> - **Livrable** : un rapport signé (signature hybride Ed25519 + ML-DSA-65), avec un avis en trois niveaux, les écarts prouvés et les empreintes du CBOM et des preuves.
> - **Limites** : ni certification, ni qualification ANSSI, ni garantie d’exhaustivité.

## Qu’est-ce que la contre-expertise d’un inventaire cryptographique ?

C’est un contrôle de second niveau. Une équipe produit l’inventaire avec des scanners, des scripts, un outil commercial ou un agent d’IA ; un tiers qui n’y a pas participé vérifie, par [sondage](https://cbom.fr/glossaire/#sondage), que ce qui est écrit est vrai et que rien d’important ne manque. Le modèle est celui de l’audit : on ne refait pas tout, on contrôle un échantillon tiré au hasard et on en déduit, avec un [niveau de confiance](https://cbom.fr/glossaire/#niveau-de-confiance) chiffré, la fiabilité de l’ensemble.

Ce protocole existe parce que produire un CBOM est devenu facile et que le prouver ne l’est pas. Les outils libres et les agents d’IA produisent un inventaire en quelques jours, mais aucun n’indique ce qu’il n’a pas vu : le NIST recommande une découverte multi-outils précisément parce qu’aucun produit ne trouve seul toutes les instances [(NCCoE, SP 1800-38B)](https://www.nccoe.nist.gov/sites/default/files/2023-12/pqc-migration-nist-sp-1800-38b-preliminary-draft.pdf). Les textes qui arrivent demandent, eux, des inventaires opposables : éléments minimaux d’un CBOM attendus de la CISA et du NIST vers le 19 mars 2027 [(EO 14412)](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks), politique cryptographique révisable exigée par DORA [(RTS 2024/1774, article 6)](https://www.springlex.eu/en/packages/dora/rts-rmf-regulation/article-6/), CBOM demandé aux fournisseurs par le guide du Campus Cyber [(juin 2026)](https://wiki.campuscyber.fr/images/f/ff/CI_PQC_GUIDE_MIGRATION_VF_CC_%283%29.pdf).

Les mots **DOIT**, **NE DOIT PAS**, **DEVRAIT** et **PEUT**, en capitales, expriment respectivement une exigence, une interdiction, une recommandation et une option, au sens de la RFC 2119 [(IETF)](https://www.rfc-editor.org/rfc/rfc2119).

## 1. Objectifs et limites

### 1.1 Ce que le protocole permet

1. Établir si un CBOM décrit fidèlement les [actifs cryptographiques](https://cbom.fr/glossaire/#actif-cryptographique) d’un périmètre (exactitude).
2. Estimer la proportion d’actifs du périmètre absents du CBOM (exhaustivité) et localiser les angles morts de la chaîne de collecte.
3. Vérifier que chaque entrée est rattachée à une preuve brute vérifiable par un tiers.
4. Produire une classification et une priorisation homogènes, comparables d’une organisation à l’autre.
5. Formaliser le résultat dans un rapport signé, réutilisable comme pièce justificative (DORA, NIS2, CRA, PCI DSS, donneurs d’ordre).

### 1.2 Ce que le protocole n’est pas

- **Pas une certification ni une qualification.** Le rapport est un avis indépendant et signé. Il ne vaut ni certification, ni qualification ANSSI, ni visa de sécurité. L’ANSSI indique d’ailleurs qu’il n’existe pas de qualification des prestataires d’accompagnement à la transition post-quantique [(FAQ ANSSI)](https://cyber.gouv.fr/enjeux-technologiques/cryptographie-post-quantique/faq-pqc/).
- **Pas une garantie d’exhaustivité.** Un sondage borne un taux d’erreur avec un niveau de confiance ; il ne prouve pas l’absence de toute erreur.
- **Pas une évaluation des implémentations.** Le protocole vérifie qu’un algorithme est utilisé et avec quels paramètres, pas qu’il est correctement implémenté (canaux auxiliaires, qualité de l’aléa, gestion de la mémoire).
- **Pas un test d’intrusion.** Aucune exploitation n’est tentée ; les collectes actives se limitent à ce que la fiche de périmètre autorise.
- **Pas une analyse de risque complète.** La priorisation (§ 8) ordonne les actifs du CBOM ; elle ne remplace pas l’analyse de risque de l’organisation.

### 1.3 Rôles et indépendance

| Rôle | Responsabilité |
|---|---|
| Commanditaire | Définit le périmètre, donne les accès et les autorisations, reçoit le rapport. |
| Équipe d’inventaire | Produit le CBOM, la [matrice de couverture](https://cbom.fr/glossaire/#couverture) et le [registre de preuves](https://cbom.fr/glossaire/#registre-de-preuves). Elle peut être interne, externe ou outillée par l’IA. |
| Contre-expert | Applique les § 6 à 9, qualifie les écarts et signe le rapport. |

Le contre-expert NE DOIT PAS avoir produit tout ou partie du CBOM qu’il contrôle, ni l’outillage principal qui l’a généré. Il DOIT déclarer dans le rapport tout lien avec l’équipe d’inventaire, avec les éditeurs des outils utilisés ou avec les fournisseurs du périmètre.

## 2. Définir le périmètre

Le périmètre DOIT être écrit avant toute collecte, dans une fiche validée par le commanditaire. Un inventaire sans périmètre ne peut être déclaré ni complet ni incomplet : il n’a pas de référence.

### 2.1 Choisir l’unité de périmètre

L’unité DOIT avoir un propriétaire et une frontière vérifiable : un service métier (le paiement en ligne), un système d’information (le SI de production d’un site), un produit et sa version (le firmware 4.2 d’un automate) ou une entité juridique. Pour un fabricant, le périmètre est le produit livré, y compris ses services cloud associés et sa chaîne de mise à jour.

### 2.2 Remplir la fiche de périmètre

| Champ | Contenu attendu | Exemple |
|---|---|---|
| Identifiant | Référence unique, citée dans le CBOM (`cbomfr:perimetre`) | PER-2026-001 |
| Unité et propriétaire | Ce qui est inventorié et qui en répond | Portail client, DSI |
| Actifs inclus | Plages IP, noms DNS, dépôts de code, registres d’images, AC internes, comptes cloud, sites et cellules OT | 3 plages, 42 dépôts, 1 AC |
| Exclusions motivées | Ce qui est exclu et pourquoi | Réseau de sûreté du site B : accès refusé par l’exploitant |
| Sources prévues | Les familles du § 3 retenues | TLS, SSH, code, PKI, firmware |
| Modes de collecte autorisés | Actif, passif, statique, déclaratif ; fenêtres horaires ; débit | Scans actifs de 20 h à 6 h |
| Données protégées | Durée de confidentialité ou d’authenticité requise (x de Mosca, § 8) | Données de santé : 20 ans |
| Référentiels | Profils de classification appliqués (§ 7.4) | ANSSI, NSA 12/2026 |
| Autorisations | Signataires et date | RSSI et exploitant, 1er décembre 2026 |

*perimetre.yaml*

```yaml
id: PER-2026-001
unite: "Portail client et ligne de production 3"
proprietaire: "DSI, équipe Web ; direction industrielle"
inclus:
  dns: ["portail.example.fr", "api.example.fr"]
  plages_ip: ["192.0.2.0/26"]
  depots: ["git.example.fr/portail/*"]
  registres_images: ["registry.example.fr/portail"]
  pki: ["AC Serveurs 1 (AD CS)"]
  ot: ["ligne 3 : automates, IHM, passerelle de télémaintenance"]
exclusions:
  - cible: "réseau de sûreté du site B"
    motif: "accès refusé par l'exploitant"
collecte:
  actif: {autorise: true, fenetre: "20:00-06:00", debit_max: "50 connexions/s"}
  passif_ot: {autorise: true, methode: "capture sur port miroir"}
  ia_hebergee: false
referentiels: ["ANSSI", "NSA-2026-12", "CNSA-2.0"]
donnees:
  - service: "Portail client"
    confidentialite_ans: 10
autorisations:
  - {nom: "RSSI", date: "2026-12-01"}
  - {nom: "Exploitant ligne 3", date: "2026-12-01"}
```

### 2.3 Autorisations et sécurité de la collecte

- Toute collecte active (scan réseau, connexion TLS ou SSH, requête OPC UA) DOIT faire l’objet d’une autorisation écrite du propriétaire des systèmes, qui précise les cibles, les horaires et le débit.
- Sur les réseaux industriels, la collecte DEVRAIT être passive : capture de trafic sur un port miroir, exports de configuration depuis les stations d’ingénierie, documentation des constructeurs. Toute requête active vers un automate ou un équipement de sûreté DOIT être validée par l’exploitant.
- Les collecteurs NE DOIVENT PAS extraire la valeur d’une clé privée ou secrète. Savoir qu’une clé existe, son type, sa taille, son empreinte et son mode de protection suffit.
- Si du code, des configurations ou des preuves sont transmis à un service d’IA hébergé, la fiche DOIT le mentionner et le commanditaire DOIT l’avoir autorisé.

## 3. Sources à collecter

Un CBOM issu d’une seule source est incomplet par construction. Le protocole impose d’examiner les dix familles de sources ci-dessous et de documenter, pour chacune, si elle est couverte, partiellement couverte, non couverte ou hors périmètre, dans une **matrice de couverture** jointe au CBOM.

| Source | Ce qu’on y trouve | Méthodes et outils | Pièges fréquents |
|---|---|---|---|
| Points d’accès TLS (externes et internes) | Versions, suites, groupe d’échange de clés négocié, certificats présentés | pqcscan, testssl.sh avec OpenSSL 3.5, `openssl s_client` ; découverte par le DNS et les journaux Certificate Transparency | Annoncé n’est pas négocié ; plusieurs noms (SNI) sur une même adresse ; ports non standard ; TLS interne oublié (LDAPS, bases de données, MQTT, API) |
| SSH | Algorithmes d’échange de clés, clés d’hôte, clés d’utilisateurs | pqcscan ssh-scan, `nmap --script ssh2-enum-algos`, `sshd -T` sur l’hôte | Clés `authorized_keys` et clés d’hôte non recensées |
| Configurations | Directives des serveurs (nginx, Apache, HAProxy), d’OpenSSL, de Java, de Windows (Schannel, GPO), d’IPsec | `nginx -T`, `sshd -T`, exports de configuration, `Get-TlsCipherSuite` | La ligne `ssl_ecdh_curve X25519:secp384r1:prime256v1;` désactive l’hybride sans erreur [(Gixy)](https://gixy.getpagespeed.com/checks/ssl-ecdh-curve/) |
| Code source et dépendances | Appels d’API cryptographiques et leurs paramètres, bibliothèques | sonar-cryptography (Java, Python, Go), requêtes CodeQL, règles Semgrep, [SBOM](https://cbom.fr/glossaire/#sbom) | Code mort, tests, cryptographie maison, paramètres calculés à l’exécution |
| Conteneurs et images | Certificats, clés, configurations OpenSSL, bibliothèques embarquées | CBOMkit-theia (images et répertoires) | Image analysée différente de celle en production |
| PKI et AD CS | Autorités, modèles, certificats émis, algorithmes et tailles, échéances | Export de la base AD CS (`certutil -view csv`), `certutil -template`, journaux CT pour les certificats publics | AC hors ligne, certificats de machines et d’utilisateurs, chaînes de signature de code |
| KMS cloud et HSM | Spécifications de clés (RSA_2048, ECC_NIST_P256, ML_DSA_65…), usages, rotation | `aws kms describe-key`, `az keyvault key show`, `gcloud kms keys describe`, `pkcs11-tool --list-objects` | Comptes cloud oubliés, clés importées, HSM partagés |
| Équipements OT | Politiques de sécurité OPC UA, protocoles industriels sur TLS, VPN de télémaintenance, certificats d’équipements | Capture passive analysée par pqcdump, exports des stations d’ingénierie, documentation constructeur | Scans actifs risqués pour certains automates ; versions figées depuis des années |
| Signature de firmware et démarrage sécurisé | Algorithme et taille des signatures de mise à jour, racine de confiance matérielle, possibilité de la changer | Paquets de mise à jour, manifestes de signature, documentation du démarrage sécurisé, questionnaire fournisseur | Racines gravées en mémoire OTP, impossibles à remplacer sur site |
| Fournisseurs, SaaS et services managés | Cryptographie hors de portée des scanners | CBOM fournisseur, questionnaire, contrats | Entrées déclaratives, à marquer comme telles (§ 5.5) |

Les commandes ci-dessous illustrent une collecte outillée. Elles DOIVENT être adaptées au périmètre autorisé ; chaque sortie est conservée telle quelle comme preuve brute.

*Exemples de collecte (à adapter au périmètre autorisé)*

```bash
# TLS : algorithmes post-quantiques annoncés, sortie JSON
pqcscan tls-scan -T cibles-tls.txt -o preuves/EV-0007-pqcscan.json

# TLS : groupe effectivement négocié (OpenSSL 3.5 ou plus récent).
# Lire la ligne « Negotiated TLS1.3 group » dans la sortie, pas seulement le code retour.
openssl s_client -connect portail.example.fr:443 -servername portail.example.fr \
  -groups X25519MLKEM768 -tls1_3 </dev/null 2>&1 | tee preuves/EV-0008-s_client.txt

# SSH : algorithmes annoncés par le serveur
nmap -p 22 --script ssh2-enum-algos bastion.example.fr -oX preuves/EV-0012-ssh.xml

# Configuration effective d'OpenSSH et de nginx, relevée sur l'hôte
sshd -T | grep -Ei '^(kexalgorithms|hostkeyalgorithms|ciphers|macs)' > preuves/EV-0013-sshd.txt
nginx -T 2>/dev/null > preuves/EV-0014-nginx-T.txt

# Conteneur : certificats, clés et configuration OpenSSL
cbomkit-theia image registry.example.fr/portail:2026.12 > preuves/EV-0020-theia.json

# Empreinte de chaque preuve, dans un manifeste
sha256sum preuves/* > preuves/MANIFEST.sha256
```

Les outils diffèrent beaucoup dans ce qu’ils couvrent réellement : le [banc d’essai de cbom.fr](https://cbom.fr/outils/benchmark) les mesure sur un corpus ouvert, et le [comparatif des outils](https://cbom.fr/outils) indique leur champ.

## 4. Champs minimaux du CBOM

### 4.1 Format

- Le CBOM DOIT être un document [CycloneDX](https://cbom.fr/glossaire/#cyclonedx) en JSON, version 1.6 ou ultérieure, valide contre le schéma officiel de sa version [(schémas CycloneDX)](https://github.com/CycloneDX/specification/tree/master/schema).
- La version 1.7 DEVRAIT être préférée quand la chaîne d’outils la produit : registres normalisés des familles d’algorithmes et des courbes, [groupes TLS](https://cbom.fr/glossaire/#groupe-tls) des [suites cryptographiques](https://cbom.fr/glossaire/#suite-cryptographique), citations de provenance [(CycloneDX 1.7)](https://cyclonedx.org/news/cyclonedx-v1.7-released).
- Chaque actif cryptographique DOIT être un composant de type `cryptographic-asset` avec un `bom-ref` unique, stable d’une version de l’inventaire à la suivante.
- Les relations (algorithme d’un certificat, clé d’un protocole, bibliothèque qui fournit un algorithme) DOIVENT passer par des références (`bom-ref`, `dependencies`), pas par du texte libre.
- Un champ non déterminé NE DOIT PAS être deviné : on l’omet, ou on utilise `unknown` quand le schéma le prévoit, et on le signale dans la liste des lacunes.

Le [validateur de cbom.fr](https://cbom.fr/validateur) contrôle le schéma et calcule un score de complétude selon les tableaux ci-dessous, sans que le fichier quitte votre navigateur.

### 4.2 Métadonnées du document

| Champ | Niveau | Commentaire |
|---|---|---|
| `bomFormat`, `specVersion` | Obligatoire | `CycloneDX` ; `1.6` ou `1.7` |
| `serialNumber` | Obligatoire | URN UUID unique par génération |
| `version` | Obligatoire | Incrémentée à chaque révision du même inventaire |
| `metadata.timestamp` | Obligatoire | Date de génération, en UTC |
| `metadata.component` | Obligatoire | L’unité de périmètre inventoriée |
| `metadata.tools` | Obligatoire | Outils de collecte et de génération, avec leur version |
| `metadata.properties` → `cbomfr:perimetre` | Obligatoire | Identifiant de la fiche de périmètre |
| `metadata.authors` | Recommandé | Équipe ou personne responsable |
| `compositions` | Recommandé | Complétude déclarée par sous-ensemble (`complete`, `incomplete`, `unknown`) |

### 4.3 Champs par type d’actif

**Algorithmes** (`assetType: algorithm`)

| Champ | Niveau | Commentaire |
|---|---|---|
| `name` | Obligatoire | Nom usuel avec ses paramètres : ML-KEM-768, ECDSA-P256-SHA256 |
| `algorithmProperties.primitive` | Obligatoire | `signature`, `kem`, `key-agree`, `ae`, `hash`, `combiner`… |
| `parameterSetIdentifier` | Obligatoire si applicable | Taille de clé ou jeu de paramètres : 768, 65, 2048, 256 |
| `curve` (1.6) ou `ellipticCurve` (1.7) | Obligatoire pour les courbes | En 1.7, nom du registre : `nist/P-256`, `other/Curve25519` |
| `algorithmFamily` (1.7) | Recommandé | Valeur du registre : [ML-KEM](https://post-quantique.fr/glossaire/#ml-kem), ECDSA, RSASSA-PSS… |
| `nistQuantumSecurityLevel` | Obligatoire | 0 pour un algorithme vulnérable au quantique |
| `classicalSecurityLevel` | Recommandé | En bits |
| `cryptoFunctions` | Recommandé | `keygen`, `sign`, `verify`, `encapsulate`… |
| `mode`, `padding` | Obligatoire si applicable | `gcm`, `cbc` ; `oaep`, `pkcs1v15` |
| `oid` | Recommandé | Quand il existe |

**Protocoles** (`assetType: protocol`)

| Champ | Niveau | Commentaire |
|---|---|---|
| `name`, `protocolProperties.type`, `version` | Obligatoire | `tls`, `ssh`, `ipsec`, `ike`… ; la 1.7 ajoute `dtls` et `quic` |
| `cipherSuites[].name` et `.algorithms` | Obligatoire | Suites négociées ou acceptées, avec les références des algorithmes |
| `cipherSuites[].tlsGroups` (1.7) | Obligatoire en 1.7 | Groupes d’échange de clés, par exemple `X25519MLKEM768` |
| `cipherSuites[].tlsSignatureSchemes` (1.7) | Recommandé | Par exemple `rsa_pss_rsae_sha256` |
| `cryptoRefArray` | Recommandé | Certificats et clés utilisés par le point d’accès |
| `ikev2TransformTypes` | Obligatoire pour IKEv2 | Transformations négociées |

**Certificats** (`assetType: certificate`)

| Champ | Niveau | Commentaire |
|---|---|---|
| `subjectName`, `issuerName` | Obligatoire |  |
| `notValidBefore`, `notValidAfter` | Obligatoire |  |
| `signatureAlgorithmRef`, `subjectPublicKeyRef` | Obligatoire | Références vers l’algorithme de signature et la clé publique |
| `certificateFormat` | Obligatoire | `X.509` en général |
| `serialNumber`, `fingerprint` (1.7) | Recommandé | Empreinte SHA-256 du certificat |

**Matériel cryptographique associé** (`assetType: related-crypto-material`)

| Champ | Niveau | Commentaire |
|---|---|---|
| `type` | Obligatoire | `private-key`, `public-key`, `secret-key`, `signature`… |
| `algorithmRef` | Obligatoire | Algorithme auquel le matériel est lié |
| `size` | Obligatoire si applicable | En bits |
| `securedBy.mechanism` | Obligatoire pour les clés privées et secrètes | `HSM`, `TPM`, `Software`… |
| `id` | Recommandé | Identifiant dans le système source : libellé HSM, ARN KMS, chemin |
| `state`, `creationDate`, `activationDate`, `expirationDate` | Recommandé | Cycle de vie de la clé |
| `value` | **Interdit** pour les clés privées et secrètes, mots de passe et jetons |  |

### 4.4 Contexte métier et propriétés du protocole

Les outils ne voient pas le contexte qui permet de prioriser. Le protocole le porte dans les `properties` CycloneDX, sous l’espace de noms `cbomfr:` (convention de ce protocole, non enregistrée dans la taxonomie CycloneDX [(taxonomie)](https://github.com/CycloneDX/cyclonedx-property-taxonomy)).

| Propriété | Niveau | Valeurs |
|---|---|---|
| `cbomfr:evidence:id` | Obligatoire | Identifiant de la preuve brute : EV-0007 |
| `cbomfr:evidence:sha256` | Obligatoire | Empreinte SHA-256 de la preuve |
| `cbomfr:evidence:method` | Obligatoire | Outil, version et commande |
| `cbomfr:collectedAt` | Obligatoire | Date de collecte, en UTC |
| `cbomfr:source` | Obligatoire | `tls`, `ssh`, `config`, `code`, `conteneur`, `pki`, `kms-hsm`, `ot`, `firmware`, `fournisseur` |
| `cbomfr:mode` | Obligatoire | `actif`, `passif`, `statique`, `déclaratif` |
| `cbomfr:classification` | Obligatoire | `QV`, `HYB`, `PQC`, `SYM`, `OBS`, `IND` (§ 7) ; pour un protocole, `:kex` et `:auth` |
| `cbomfr:flags` | Recommandé | `C256`, `RACINE-FAIBLE`, `REPLI-CLASSIQUE`, `NON-MAJ`… |
| `cbomfr:service`, `cbomfr:owner` | Recommandé | Service métier et propriétaire |
| `cbomfr:dataLifetimeYears` | Recommandé | Durée de confidentialité (x de Mosca) |
| `cbomfr:migrationYears` | Recommandé | Durée de migration estimée (y de Mosca) |
| `cbomfr:exposure` | Recommandé | `internet`, `interne`, `isolé` |
| `cbomfr:updatable` | Recommandé | `oui`, `sous condition`, `non` |
| `cbomfr:priority` | Recommandé | `P1` à `P4` (§ 8) |

### 4.5 Ce qui ne doit jamais figurer dans un CBOM

- La valeur d’une clé privée ou secrète, d’un mot de passe ou d’un jeton : le champ `value` est interdit pour ces types.
- Les identifiants d’accès aux systèmes inventoriés.
- Les données personnelles non nécessaires, comme les noms des porteurs de certificats d’utilisateurs : on utilise un identifiant ou un agrégat.

Le CBOM reste un document sensible, puisqu’il localise les faiblesses. Il DOIT être classé et diffusé comme un rapport d’audit. Le [guide du format CycloneDX](https://cbom.fr/cyclonedx-cbom) montre un exemple complet qui respecte ces règles.

## 5. Exigences de preuve

### 5.1 Pas de preuve, pas d’entrée

Chaque occurrence d’un actif DOIT renvoyer à au moins une **preuve brute** qui permet à un tiers de constater l’actif sans faire confiance à l’équipe d’inventaire ni à son outillage. Un constat formulé par un modèle d’IA n’est pas une preuve : seule la sortie de l’outil ou du système l’est. Les définitions d’algorithmes, référencées par plusieurs occurrences, sont prouvées par ces occurrences.

### 5.2 Contenu d’une preuve brute

| Élément | Exigence |
|---|---|
| Identifiant | EV-nnnn, unique dans l’inventaire |
| Fichier | Sortie originale et non retouchée (JSON, XML, texte, capture réseau), jamais une reformulation |
| Empreinte | SHA-256 du fichier |
| Méthode | Outil, version, commande complète ou requête |
| Date | Horodatage UTC du début de la collecte |
| Auteur | Personne ou compte qui a exécuté la collecte |
| Cible | Hôte et port, chemin, dépôt et commit, image et condensat, numéro de série |
| Mode | Actif, passif, statique ou déclaratif |

### 5.3 Rattachement dans CycloneDX

- `evidence.occurrences[].location` DOIT indiquer où l’actif a été observé : hôte et port, fichier, équipement. Pour le code, `line`, `symbol` et `additionalContext` DEVRAIENT être renseignés.
- Les propriétés `cbomfr:evidence:id` et `cbomfr:evidence:sha256` DOIVENT relier l’entrée au registre de preuves.
- En CycloneDX 1.7, les citations (`citations`) DEVRAIENT attribuer les champs à l’outil qui les a produits, avec un pointeur JSON et un horodatage.

*Rattachement d'une entrée à sa preuve*

```json
"evidence": {
  "occurrences": [{
    "location": "portail.example.fr:443",
    "additionalContext": "Groupe négocié lu dans le ServerHello : X25519MLKEM768 (0x11EC)"
  }]
},
"properties": [
  { "name": "cbomfr:evidence:id", "value": "EV-0007" },
  { "name": "cbomfr:evidence:sha256", "value": "9f2c…41e7" },
  { "name": "cbomfr:evidence:method", "value": "pqcscan 0.8.0 tls-scan ; openssl s_client (OpenSSL 3.5)" },
  { "name": "cbomfr:collectedAt", "value": "2026-12-05T14:02:11Z" }
]
```

### 5.4 Registre de preuves et intégrité

- Toutes les preuves DOIVENT être listées dans un registre (CSV ou JSON Lines) qui reprend les éléments du § 5.2.
- Un manifeste `MANIFEST.sha256` DOIT lister l’empreinte de chaque fichier ; l’empreinte du manifeste est reportée dans le rapport signé.
- Une preuve NE DOIT PAS être modifiée après enregistrement : une nouvelle collecte produit une nouvelle preuve.

*preuves/registre.jsonl (une ligne par preuve)*

```json
{"id":"EV-0007","fichier":"EV-0007-pqcscan.json","sha256":"9f2c…41e7","methode":"pqcscan 0.8.0 tls-scan -T cibles-tls.txt","date":"2026-12-05T14:02:11Z","auteur":"equipe-inventaire","cible":"portail.example.fr:443","mode":"actif"}
```

### 5.5 Entrées déclaratives

Quand un actif n’est connu que par son fournisseur (questionnaire, documentation, CBOM fournisseur), l’entrée porte le mode `déclaratif` et sa preuve est le document reçu, haché comme les autres. Les entrées déclaratives sont comptées à part dans le rapport ; elles ne peuvent pas, seules, fonder un avis favorable sur leur strate.

### 5.6 Conservation et confidentialité

Les preuves DOIVENT être conservées au moins jusqu’à la version suivante de l’inventaire et pendant la durée exigée par le référentiel du commanditaire, dans un stockage chiffré à accès restreint. Elles NE DOIVENT contenir aucune valeur de clé privée ou secrète.

## 6. Contre-vérification par sondage

### 6.1 Deux questions, deux sens de contrôle

| Test | Question | Sens du contrôle | Population |
|---|---|---|---|
| Exactitude | Les entrées du CBOM sont-elles vraies ? | Du CBOM vers la preuve, puis vers le système | Les occurrences du CBOM |
| Exhaustivité | Les actifs du périmètre sont-ils tous dans le CBOM ? | Du système vers le CBOM | Les actifs d’une collecte indépendante et les cas témoins |

Relire le CBOM ne teste que l’exactitude. Les [faux négatifs](https://cbom.fr/glossaire/#faux-negatif), qui sont les erreurs les plus coûteuses, ne se voient qu’en partant de l’extérieur de l’inventaire.

### 6.2 Population et strates

L’unité de sondage est l’**occurrence** : un actif observé à un emplacement (un groupe TLS sur un hôte et un port, un certificat sur un serveur, un appel d’API à une ligne de code, une clé dans un HSM). Les occurrences sont réparties en strates, tirées séparément :

| Strate | Contenu |
|---|---|
| S1 | Points d’accès réseau : TLS, SSH, IPsec |
| S2 | Certificats et PKI |
| S3 | Code et dépendances |
| S4 | Conteneurs et hôtes (configurations) |
| S5 | Clés : KMS, HSM, fichiers |
| S6 | OT et firmware |
| S7 | Entrées déclaratives (fournisseurs) |

Une strate dont l’effectif est inférieur à la taille d’échantillon DOIT être contrôlée en totalité. Les racines de confiance, les clés de signature de firmware et les passerelles VPN DEVRAIENT être contrôlées en totalité quel que soit leur nombre.

### 6.3 Taille d’échantillon

Avec la règle d’acceptation à zéro écart, la taille d’échantillon d’une grande strate est le plus petit entier *n* tel que (1 − *p*)^*n* ≤ 1 − *C*, soit *n* = ⌈ ln(1 − *C*) / ln(1 − *p*) ⌉, où *C* est le niveau de confiance et *p* le [taux d’écart tolérable](https://cbom.fr/glossaire/#taux-tolerable).

| Niveau de confiance | Taux d’écart tolérable | Taille d’échantillon (0 écart accepté) |
|---|---|---|
| 90 % | 10 % | 22 |
| 90 % | 5 % | 45 |
| 95 % | 10 % | 29 |
| 95 % | 5 % | 59 |
| 95 % | 3 % | 99 |
| 99 % | 5 % | 90 |

Le profil par défaut du protocole est **95 % de confiance et 5 % de taux tolérable**. Pour une strate de taille finie *N*, le calcul exact suit la loi hypergéométrique : à 95 % et 5 %, il faut contrôler 19 occurrences sur 20, 31 sur 50, 45 sur 100, 51 sur 200, 56 sur 500 et 57 sur 1 000. Le script du § 6.4 fait ce calcul.

### 6.4 Tirage reproductible

Le tirage DOIT être reproductible par un tiers. La graine est la concaténation de l’empreinte SHA-256 du CBOM livré et d’une valeur choisie par le contre-expert **après** réception du CBOM, consignée dans le rapport. Les occurrences sont triées par l’empreinte SHA-256 de « graine + identifiant de l’occurrence », et les *n* premières sont retenues.

*sondage.py (licence CC BY 4.0)*

```python
import hashlib
import math

def taille_echantillon(N, confiance=0.95, tolerable=0.05):
    """Plus petit n tel qu'un échantillon sans écart exclut un taux >= tolerable (loi hypergéométrique)."""
    D = max(1, math.ceil(tolerable * N))  # entrées erronées au seuil tolérable
    for n in range(1, N + 1):
        if math.comb(N - D, n) / math.comb(N, n) <= 1 - confiance:
            return n
    return N

def borne_superieure(N, n, k, confiance=0.95):
    """Borne supérieure du taux d'écart d'une strate de N occurrences, après k écarts sur n tirées."""
    def p_au_plus_k(D):
        return sum(math.comb(D, i) * math.comb(N - D, n - i) for i in range(min(k, D) + 1)) / math.comb(N, n)
    D = k
    while D + 1 <= N and p_au_plus_k(D + 1) > 1 - confiance:
        D += 1
    return D / N

def tirage(occurrences, n, graine):
    """Tirage reproductible : tri par SHA-256(graine + identifiant)."""
    cle = lambda o: hashlib.sha256((graine + o).encode()).hexdigest()
    return sorted(occurrences, key=cle)[:n]

# Exemple : strate S1 de 180 occurrences « bom-ref#emplacement »
graine = "<SHA-256 du CBOM>" + "<valeur choisie après réception>"
occurrences = [f"crypto/protocol/tls13@hote{i}:443#hote{i}:443" for i in range(180)]
n = taille_echantillon(len(occurrences))
echantillon = tirage(occurrences, n, graine)
```

### 6.5 Test d’exactitude

Pour chaque occurrence tirée, le contre-expert :

1. retrouve la preuve brute par `cbomfr:evidence:id` et vérifie son empreinte dans le manifeste ;
2. vérifie que la preuve établit l’actif : même cible, même algorithme, mêmes paramètres ;
3. recollecte de façon indépendante quand c’est possible (nouvelle connexion TLS, nouvel export, relecture du code au commit indiqué), avec un outil différent de celui de l’équipe d’inventaire ;
4. vérifie la classification (§ 7) et les références (certificat vers algorithme, clé vers algorithme) ;
5. consigne le résultat : conforme, écart (avec sa gravité) ou non vérifiable (avec son motif).

Une entrée dont la preuve manque, ou dont l’empreinte ne correspond pas au manifeste, est un écart majeur, même si l’actif existe.

### 6.6 Test d’exhaustivité

Trois contrôles complémentaires partent de l’extérieur de l’inventaire.

1. **Collecte indépendante.** Le contre-expert collecte lui-même un échantillon du périmètre, avec d’autres outils que ceux de l’équipe d’inventaire : tirage d’adresses et de ports dans les plages autorisées, de dépôts dans la liste des dépôts, d’images dans le registre, de certificats dans la base de l’AC, de clés dans les listes des KMS. Chaque actif trouvé DOIT figurer dans le CBOM.
2. **Cas témoins.** Avant l’inventaire, et avec l’accord du commanditaire, on place dans le périmètre des actifs connus : un point d’accès TLS avec un groupe précis, un certificat RSA-2048 au nom unique, un appel ECDSA P-256 dans un dépôt, une clé de test dans le KMS. Chaque cas témoin manqué est un écart critique pour sa source et révèle un angle mort. Le kit expérimental de Snyk Labs pour agents de code inclut lui aussi des cas de test à réponse connue [(Snyk, 4 décembre 2026)](https://snyk.io/blog/nsa-post-quantum-cryptography-inventory-cbom/).
3. **Matrice de couverture.** Chaque case « non couvert » DOIT être justifiée ; chaque case « couvert » DOIT être confirmée par au moins un actif tiré.

Le taux d’actifs manquants est calculé par strate, avec la même lecture statistique que l’exactitude (§ 6.8).

### 6.7 Qualification des écarts

| Gravité | Définition | Exemples |
|---|---|---|
| Critique (E1) | Actif vulnérable au quantique absent du CBOM, ou classé à tort comme protégé, sur un usage prioritaire | Racine de signature de firmware ECDSA P-256 absente ; point d’accès noté hybride qui négocie X25519 seul ; cas témoin manqué |
| Majeur (E2) | Entrée fausse ou non prouvée | Taille de clé erronée ; preuve manquante ou empreinte non concordante ; groupe annoncé recensé comme négocié |
| Mineur (E3) | Erreur sans effet sur la classification ni sur la priorité | Date d’expiration erronée d’un certificat non prioritaire ; [OID](https://cbom.fr/glossaire/#oid) absent |

Tout écart critique DOIT entraîner une extension de l’échantillon de la strate concernée (second tirage de même taille, avec une nouvelle valeur de graine).

### 6.8 Lecture des résultats et formulation de l’avis

Avec *k* écarts critiques ou majeurs observés sur *n* occurrences tirées dans une strate de *N* occurrences, la borne supérieure du taux d’écart au niveau de confiance *C* se calcule avec la loi hypergéométrique : c’est la fonction `borne_superieure` du script du § 6.4, cohérente avec le calcul de la taille d’échantillon. Pour une grande strate, elle rejoint la borne unilatérale de Clopper-Pearson, qui donne au profil par défaut (95 %) :

| Écarts observés (E1 + E2) | n = 22 | n = 29 | n = 59 | n = 99 |
|---|---|---|---|---|
| 0 | 12,7 % | 9,8 % | 5,0 % | 3,0 % |
| 1 | 19,8 % | 15,3 % | 7,8 % | 4,7 % |
| 2 | 25,9 % | 20,2 % | 10,3 % | 6,2 % |
| 3 | 31,6 % | 24,6 % | 12,6 % | 7,6 % |

- **Avis favorable** : aucun écart critique non corrigé, tous les cas témoins retrouvés, et une borne supérieure inférieure ou égale au taux tolérable dans chaque strate, pour l’exactitude comme pour l’exhaustivité.
- **Avis favorable avec réserves** : aucun écart critique non corrigé, mais une borne supérieure au-dessus du taux tolérable dans au moins une strate, ou des strates non couvertes dont l’exclusion est justifiée.
- **Avis défavorable** : au moins un écart critique non corrigé, un cas témoin manqué sans correction, ou une borne supérieure dépassant le double du taux tolérable dans une strate prioritaire.

Un écart corrigé pendant la mission est vérifié de nouveau et reste mentionné dans le rapport avec l’état avant et après correction.

## 7. Grille de classification

### 7.1 Classes

| Code | Classe | Exemples | Fondement |
|---|---|---|---|
| QV | Vulnérable au quantique | RSA (toutes tailles), ECDH, ECDSA, EdDSA (P-256, P-384, X25519, Ed25519…), DH, DSA | Problèmes de factorisation et de logarithme discret ; le NIST prévoit de déprécier ces algorithmes après 2030 et de les interdire après 2035 [(NIST IR 8547)](https://csrc.nist.gov/pubs/ir/8547/final) |
| HYB | Hybride | [X25519MLKEM768](https://post-quantique.fr/glossaire/#x25519mlkem768), SecP256r1MLKEM768, SecP384r1MLKEM1024 (TLS 1.3) ; mlkem768x25519-sha256 (SSH) ; signatures composites [ML-DSA](https://post-quantique.fr/glossaire/#ml-dsa) | RFC 10024 [(IETF)](https://www.rfc-editor.org/rfc/rfc10024), RFC 10042, RFC 10073 ; [hybridation](https://post-quantique.fr/glossaire/#hybridation) exigée par l’ANSSI dans son périmètre réglementé [(FAQ ANSSI)](https://cyber.gouv.fr/enjeux-technologiques/cryptographie-post-quantique/faq-pqc/) |
| PQC | Post-quantique normalisé | ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205), LMS et XMSS | Normes du NIST du 13 août 2024 [(NIST)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards) ; LMS et XMSS retenus par CNSA 2.0 pour signer logiciels et firmware [(NSA)](https://www.nsa.gov/Press-Room/News-Highlights/Article/Article/3148990/nsa-releases-future-quantum-resistant-qr-algorithm-requirements-for-national-se/) |
| SYM | Symétrique ou hachage | AES-256-GCM, ChaCha20-Poly1305, SHA-384, SHA-3, HMAC | Non concernés de la même façon ; CNSA 2.0 exige AES-256 et SHA-384 ou SHA-512 |
| OBS | Obsolète | MD5, SHA-1 en signature, DES, 3DES, RC4, RSA de moins de 2 048 bits | À retirer indépendamment de la menace quantique |
| IND | Indéterminé | Algorithme ou paramètres inconnus | À instruire ; jamais compté comme conforme |

FN-DSA (FIPS 206) et HQC ne sont pas finalisés au 6 décembre 2026 [(NIST)](https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization) : ils sont classés PQC avec le signalement `NON-NIST`, comme les hybrides non normalisés par le NIST (sntrup761x25519-sha512 en SSH, par exemple).

### 7.2 Signalements complémentaires

Les signalements ne changent pas la classe ; ils modulent la priorité.

| Signalement | Objet | Fondement |
|---|---|---|
| `C256` | Courbes de 256 bits (P-256, X25519, Ed25519, secp256k1, brainpoolP256r1) en ECDH, ECDSA ou EdDSA | L’avis de la NSA de décembre 2026 demande de recenser les courbes autres que P-384 et P-521, ainsi qu’EdDSA [(Valsorda)](https://words.filippo.io/nsa-advisory/) ; Chrome cessera de faire confiance aux clés d’AC P-256 le 15 mars 2027 [(The Register)](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707). Que les faiblesses de décembre visent ces courbes reste une **inférence d’experts, pas une confirmation** ; Rob Joyce, ancien responsable cyber de la NSA, juge l’ECC « still solid » [(The Register)](https://www.theregister.com/security/2026/12/04/calm-the-fud-down-and-use-post-quantum-cryptography-says-former-nsa-cyber-boss/5314463). |
| `RACINE-FAIBLE` | Clé de racine ou d’AC inférieure à RSA-3072 ou à P-384 | L’avis de la NSA demande de vérifier l’usage de RSA-3072 ou de P-384 pour les racines ; Let’s Encrypt recommande désormais ECDSA P-384 et RSA-3072 par défaut [(Let’s Encrypt)](https://letsencrypt.org/2026/12/03/crypto-algorithms) |
| `DH-DEPRECIE` | Groupes Diffie-Hellman dépréciés | Avis de la NSA, décembre 2026 |
| `COUPLAGE` | Cryptographie à base de couplages (courbes BLS, BN) | Avis de la NSA, décembre 2026 |
| `REPLI-CLASSIQUE` | Point d’accès hybride qui accepte encore un échange purement classique | Un serveur qui accepte les poignées de main classiques reste exposé au repli [(Cloudflare)](https://blog.cloudflare.com/post-quantum-eo-2026) |
| `ANNONCE-SEUL` | Algorithme annoncé, jamais observé négocié | pqcscan indique les algorithmes annoncés par le serveur [(Help Net Security)](https://www.helpnetsecurity.com/2025/07/14/pqcscan-open-source-post-quantum-cryptography-scanner/) |
| `NON-MAJ` | Actif impossible à mettre à jour sans changer le matériel | La NSA donne la priorité aux signatures de firmware et aux racines de confiance matérielles, parfois impossibles à mettre à jour après l’achat [(The Quantum Insider)](https://thequantuminsider.com/2026/12/02/nsa-faster-post-quantum-cryptography-migration/) |
| `NON-NIST` | Algorithme post-quantique ou hybride non normalisé par le NIST |  |
| `SYM-128` | Symétrique de 128 bits quand le profil CNSA 2.0 s’applique | CNSA 2.0 |

### 7.3 Règles pour les cas mixtes

1. **Un protocole a deux classes.** Un point d’accès est classé séparément pour l’établissement de clés (`cbomfr:classification:kex`) et pour l’authentification (`cbomfr:classification:auth`). TLS 1.3 avec X25519MLKEM768 et un certificat RSA-2048 donne : échange de clés HYB, authentification QV. C’est le cas général en décembre 2026, où l’authentification repose encore partout sur des certificats classiques.
2. **Négocié, pas annoncé.** Un point d’accès réseau est classé d’après le groupe effectivement négocié avec un client représentatif, prouvé par la poignée de main. Un support seulement annoncé reçoit le signalement `ANNONCE-SEUL`.
3. **Hybride signifie deux composants utilisés ensemble.** X25519 seul, à côté d’un ML-KEM utilisé ailleurs, n’est pas un hybride.
4. **Le maillon le plus faible.** Une chaîne (certificats, ou signature de firmware et racine) prend la classe de sa signature la plus faible à longue durée de vie : un certificat feuille ML-DSA sous une racine RSA-2048 reste QV pour la chaîne, avec `RACINE-FAIBLE`.
5. **L’indéterminé reste indéterminé.** Une entrée IND n’est jamais comptée comme conforme ; sa proportion par strate figure dans le rapport.

### 7.4 Profils de référence

| Profil | Ce qu’il ajoute à la lecture | Source |
|---|---|---|
| ANSSI | Hybridation obligatoire dans le périmètre réglementé, sauf signatures à base de hachage ; paramètres les plus élevés possibles ; systèmes sensibles migrés d’ici fin 2030 | [FAQ ANSSI](https://cyber.gouv.fr/enjeux-technologiques/cryptographie-post-quantique/faq-pqc/), [avis du 4 décembre 2026](https://www.lemondeinformatique.fr/cybersecurite-conformite/ia-et-cryptographie-l-anssi-maintient-le-cap-sur-2030) |
| NSA, décembre 2026 | Recensement des courbes autres que P-384 et P-521, d’EdDSA, des groupes DH dépréciés et des couplages ; échange hybride selon la RFC 10024 ; racines en RSA-3072 ou P-384 | [lecture de Filippo Valsorda](https://words.filippo.io/nsa-advisory/) |
| CNSA 2.0 | ML-KEM-1024, ML-DSA-87, AES-256, SHA-384 ou SHA-512 ; LMS et XMSS pour signer logiciels et firmware | [NSA](https://www.nsa.gov/Press-Room/News-Highlights/Article/Article/3148990/nsa-releases-future-quantum-resistant-qr-algorithm-requirements-for-national-se/) |
| NIST IR 8547 | Dépréciation des algorithmes vulnérables au quantique après 2030, interdiction après 2035 | [NIST](https://csrc.nist.gov/pubs/ir/8547/final) |
| PCI DSS 4.0.1 | Inventaire des suites et protocoles cryptographiques, revu au moins tous les 12 mois (exigence 12.3.3) | [PCI SSC](https://www.pcisecuritystandards.org/document_library/) |

Le [validateur](https://cbom.fr/validateur) applique ces profils à votre CBOM et liste les constats règle par règle.

## 8. Priorisation

### 8.1 L’inégalité de Mosca

Soit *x* la durée pendant laquelle les données protégées doivent rester confidentielles (ou une signature rester fiable), *y* la durée nécessaire pour migrer l’actif, et *z* le délai avant qu’un attaquant puisse casser l’algorithme. Si *x* + *y* > *z*, l’actif est déjà en retard [(Global Risk Institute)](https://globalriskinstitute.org/mp-files/quantum-threat-timeline-report-2024-executive-summary.pdf).

*z* est inconnu. Le protocole retient deux scénarios, notés dans le rapport : **z = 2030**, scénario prudent cohérent avec l’échéance de fin 2030 fixée par l’ANSSI pour les systèmes sensibles, et **z = 2035**, horizon d’interdiction du NIST. Pour situer *z*, le Global Risk Institute estime à 28 à 49 % la probabilité qu’un ordinateur quantique capable de casser la cryptographie existe d’ici dix ans (rapport du 9 mars 2026) [(GRI)](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b/). Depuis décembre 2026, la cryptanalyse assistée par l’IA ajoute une incertitude indépendante du matériel quantique.

| Actif | x | y | Lecture avec z = 2030 (4 ans) |
|---|---|---|---|
| Échange de clés TLS d’un portail de données de santé | 20 ans | 1 an | 21 > 4 : en retard, les données captées aujourd’hui sont exposées |
| Racine de signature du firmware d’un automate | 20 ans (durée de vie) | 4 ans (nouveau matériel) | 24 > 4 : en retard |
| Certificat interne renouvelé tous les 90 jours, sans donnée durable | ≈ 0 | 1 an | 1 ≤ 4 : à suivre |

### 8.2 Les trois critères Europol

Le rapport du Quantum Safe Financial Forum d’Europol (janvier 2026) recommande d’inventorier les cas d’usage métier qui reposent sur la cryptographie à clé publique, puis de noter le risque de chacun selon trois paramètres : la durée de vie des données protégées, le coût d’exécution de la migration et les dépendances externes [(Europol)](https://www.europol.europa.eu/cms/sites/default/files/documents/Post-quantum-cryptography-report.pdf). Le protocole les rattache à Mosca : la durée de vie donne *x*, le coût d’exécution renseigne *y*, et les dépendances externes signalent qu’un tiers doit agir (fournisseur, constructeur, éditeur).

### 8.3 Niveaux de priorité

| Priorité | Règle | Exemples |
|---|---|---|
| P1 | QV, *x* + *y* > *z* pour z = 2030, et au moins une aggravation : exposition à Internet, signature ou racine à longue durée de vie, signalement `NON-MAJ` | Racines de firmware, racines de PKI, VPN transportant des données durables, TLS de portails sensibles |
| P2 | QV et *x* + *y* > *z* pour z = 2030, sans aggravation ; ou `C256`, `RACINE-FAIBLE` sur une clé durable ; ou IND non instruit | Services internes à données durables |
| P3 | QV, *x* + *y* ≤ *z* pour 2030 mais > *z* pour 2035 | Sessions courtes, certificats renouvelés souvent |
| P4 | HYB, PQC ou SYM conformes au profil ; ou QV avec *x* + *y* ≤ *z* pour 2035 | Suivi seulement |

Les signatures méritent une attention particulière : la NSA place en tête les signatures de firmware et les racines de confiance matérielles [(The Quantum Insider)](https://thequantuminsider.com/2026/12/02/nsa-faster-post-quantum-cryptography-migration/), parce qu’une racine gravée dans un équipement doit être remplacée bien avant qu’un attaquant ne puisse la contrefaire.

## 9. Modèle de rapport signé

### 9.1 Structure obligatoire

1. **Identification** : commanditaire, contre-expert, dates, version du protocole (0.1) et son adresse.
2. **Objet et périmètre** : référence de la fiche, unités, exclusions.
3. **Pièces examinées** : CBOM (nom, version, `serialNumber`, SHA-256), registre de preuves (SHA-256 du manifeste), matrice de couverture.
4. **Avis** : favorable, favorable avec réserves ou défavorable, formulé selon le § 9.2.
5. **Méthode** : strates, tailles d’échantillon, confiance et taux tolérable, graine du tirage, outils de recollecte.
6. **Résultats d’exactitude** par strate : *n*, écarts par gravité, borne supérieure.
7. **Résultats d’exhaustivité** par strate, cas témoins retrouvés et manqués.
8. **Liste des écarts** : identifiant, gravité, entrée, constat, preuve, correction éventuelle.
9. **Synthèse de classification** : occurrences par classe et par signalement, part d’IND et d’entrées déclaratives.
10. **Priorités** : liste des P1, effectifs de P2 à P4.
11. **Limites** : ce qui n’a pas été couvert, et pourquoi.
12. **Déclaration d’indépendance et signature.**

Un [exemple complet de rapport](https://cbom.fr/exemple-de-rapport), établi pour une entreprise fictive, applique cette structure ; le [modèle vierge](https://cbom.fr/modeles/rapport-contre-expertise-cbom-v0.1.md) est téléchargeable.

### 9.2 Formulation de l’avis

La formulation est négative, comme en audit : le contre-expert dit ce qu’il n’a pas trouvé, dans les limites chiffrées du sondage.

*Formulations types*

```text
Avis favorable
« Sur la base d'un contrôle par sondage conduit selon le protocole cbom.fr v0.1, nous n'avons
relevé aucun élément conduisant à penser que l'inventaire [nom, SHA-256] ne décrit pas les actifs
cryptographiques du périmètre [référence] avec un taux d'écart inférieur à [p] %, au niveau de
confiance de [C] %, pour l'exactitude comme pour l'exhaustivité. »

Avis favorable avec réserves
« … à l'exception des strates [S…], pour lesquelles la borne supérieure du taux d'écart atteint
[x] %, et de la strate [S…], exclue pour le motif suivant : […]. »

Avis défavorable
« Nous avons relevé [k] écarts critiques non corrigés, dont [description]. L'inventaire ne peut
pas être considéré comme fiable sur les strates [S…]. »
```

### 9.3 Signature et intégrité

- Le rapport est un PDF accompagné de **deux signatures détachées sur les mêmes octets** : Ed25519 et ML-DSA-65. Le rapport n’est authentique que si **les deux** signatures sont valides : la signature classique protège aujourd’hui, la signature post-quantique protège demain.
- Les empreintes SHA-256 du CBOM examiné et du manifeste de preuves sont reportées dans le rapport, pour que toute modification ultérieure soit détectable.
- L’empreinte SHA-256 de chaque rapport émis est publiée sur la page [Vérifier un rapport](https://cbom.fr/verifier), qui donne les clés publiques et les commandes OpenSSL 3.5 de vérification.
- CycloneDX permet en outre de signer le CBOM lui-même (signature JSF intégrée au document).

## 10. Gouvernance du protocole

- **Versions.** Les versions 0.x sont des projets ouverts aux commentaires. La version 1.0 intégrera les éléments minimaux de CBOM que la CISA et le NIST doivent publier vers le 19 mars 2027 en application de l’EO 14412 [(Federal Register)](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks).
- **Commentaires.** Propositions et corrections : contact@post-quantique.fr, objet « Protocole CBOM ». Chaque modification est datée dans le journal ci-dessous.
- **Licence.** Creative Commons CC BY 4.0 [(Creative Commons)](https://creativecommons.org/licenses/by/4.0/deed.fr) : vous pouvez copier, adapter et utiliser le protocole, y compris commercialement, en citant « post-quantique.fr, Protocole ouvert de [contre-expertise](https://cbom.fr/glossaire/#contre-expertise) d’[inventaire cryptographique](https://cbom.fr/glossaire/#inventaire-cryptographique) (CBOM), version 0.1, cbom.fr ».
- **Correspondances.** Le protocole sert le livrable 1.4 (inventaire cryptographique complet) de la phase de préparation du guide du Campus Cyber [(Campus Cyber)](https://wiki.campuscyber.fr/images/f/ff/CI_PQC_GUIDE_MIGRATION_VF_CC_%283%29.pdf) et traite l’inventaire comme un processus continu, ainsi que le recommande l’ETSI [(ETSI TR 103 619)](https://etsi.org/deliver/etsi_tr/103600_103699/103619/01.01.01_60/tr_103619v010101p.pdf).

## 11. Journal des modifications

| Version | Date | Modifications |
|---|---|---|
| 0.1 | 6 décembre 2026 | Publication initiale : périmètre, dix familles de sources, champs minimaux CycloneDX 1.6 et 1.7, exigences de preuve, sondage stratifié et reproductible, grille de classification avec le [signalement C256](https://cbom.fr/glossaire/#signalement-c256) issu de l’avis de la NSA de décembre 2026, priorisation Mosca et Europol, modèle de rapport et signature hybride Ed25519 + ML-DSA-65. |

## Annexe : liste de contrôle du contre-expert

- Fiche de périmètre validée, exclusions motivées, autorisations datées.
- CBOM valide contre le schéma CycloneDX de sa version ; `bom-ref` uniques ; références résolues.
- Matrice de couverture complète, chaque « non couvert » justifié.
- Registre de preuves et manifeste SHA-256 reçus ; empreinte du manifeste notée.
- Graine du tirage consignée ; tailles d’échantillon calculées par strate.
- Exactitude : chaque occurrence tirée vérifiée sur preuve, puis recollectée si possible.
- Exhaustivité : collecte indépendante faite ; cas témoins recherchés.
- Écarts qualifiés E1, E2, E3 ; extension d’échantillon après tout écart critique.
- Classification et signalements contrôlés ; priorités P1 listées.
- Avis formulé selon le § 9.2 ; déclaration d’indépendance ; double signature Ed25519 + ML-DSA-65 ; empreinte publiée.

## Sources

Consultées le 6 décembre 2026. Les dates entre parenthèses sont celles des publications.

1. [NIST NCCoE, SP 1800-38B, découverte cryptographique (projet préliminaire, décembre 2023)](https://www.nccoe.nist.gov/sites/default/files/2023-12/pqc-migration-nist-sp-1800-38b-preliminary-draft.pdf)
2. [Federal Register, EO 14412 (25 juin 2026)](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks)
3. [Règlement délégué (UE) 2024/1774 (RTS DORA), article 6](https://www.springlex.eu/en/packages/dora/rts-rmf-regulation/article-6/)
4. [Campus Cyber, guide de migration vers la cryptographie post-quantique (juin 2026)](https://wiki.campuscyber.fr/images/f/ff/CI_PQC_GUIDE_MIGRATION_VF_CC_%283%29.pdf)
5. [IETF RFC 2119, mots-clés d’exigence](https://www.rfc-editor.org/rfc/rfc2119)
6. [ANSSI, FAQ sur la cryptographie post-quantique](https://cyber.gouv.fr/enjeux-technologiques/cryptographie-post-quantique/faq-pqc/)
7. [Gixy, contrôle ssl_ecdh_curve](https://gixy.getpagespeed.com/checks/ssl-ecdh-curve/)
8. [CycloneDX, schémas JSON officiels (1.6, 1.7, cryptography-defs)](https://github.com/CycloneDX/specification/tree/master/schema)
9. [CycloneDX, sortie de la version 1.7 (21 octobre 2025)](https://cyclonedx.org/news/cyclonedx-v1.7-released)
10. [CycloneDX, taxonomie des propriétés](https://github.com/CycloneDX/cyclonedx-property-taxonomy)
11. [Snyk Labs, CBOM Agentic Toolkit (4 décembre 2026)](https://snyk.io/blog/nsa-post-quantum-cryptography-inventory-cbom/)
12. [NIST IR 8547, version finale (27 octobre 2026)](https://csrc.nist.gov/pubs/ir/8547/final)
13. [IETF RFC 10024, échange de clés hybride pour TLS 1.3 (août 2026)](https://www.rfc-editor.org/rfc/rfc10024)
14. [NIST, publication de FIPS 203, 204 et 205 (13 août 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
15. [NSA, annonce de CNSA 2.0 (septembre 2022)](https://www.nsa.gov/Press-Room/News-Highlights/Article/Article/3148990/nsa-releases-future-quantum-resistant-qr-algorithm-requirements-for-national-se/)
16. [NIST CSRC, normalisation de la cryptographie post-quantique](https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization)
17. [Filippo Valsorda, lecture de l’avis de la NSA (2 décembre 2026)](https://words.filippo.io/nsa-advisory/)
18. [The Register, Chrome, Mozilla et P-256 (4 décembre 2026)](https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707)
19. [The Register, entretien avec Rob Joyce (4 décembre 2026)](https://www.theregister.com/security/2026/12/04/calm-the-fud-down-and-use-post-quantum-cryptography-says-former-nsa-cyber-boss/5314463)
20. [Let’s Encrypt, choix d’algorithmes (3 décembre 2026)](https://letsencrypt.org/2026/12/03/crypto-algorithms)
21. [Cloudflare, analyse de l’EO 14412 (juin 2026)](https://blog.cloudflare.com/post-quantum-eo-2026)
22. [Help Net Security, présentation de pqcscan (14 juillet 2025)](https://www.helpnetsecurity.com/2025/07/14/pqcscan-open-source-post-quantum-cryptography-scanner/)
23. [The Quantum Insider, avis de la NSA (2 décembre 2026)](https://thequantuminsider.com/2026/12/02/nsa-faster-post-quantum-cryptography-migration/)
24. [Le Monde Informatique, « l’ANSSI maintient le cap sur 2030 » (4 décembre 2026)](https://www.lemondeinformatique.fr/cybersecurite-conformite/ia-et-cryptographie-l-anssi-maintient-le-cap-sur-2030)
25. [PCI SSC, bibliothèque documentaire (PCI DSS v4.0.1)](https://www.pcisecuritystandards.org/document_library/)
26. [Global Risk Institute, théorème de Mosca (résumé 2024)](https://globalriskinstitute.org/mp-files/quantum-threat-timeline-report-2024-executive-summary.pdf)
27. [Global Risk Institute, Quantum Threat Timeline (mars 2026)](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b/)
28. [Europol QSFF, rapport sur la cryptographie post-quantique (janvier 2026)](https://www.europol.europa.eu/cms/sites/default/files/documents/Post-quantum-cryptography-report.pdf)
29. [Creative Commons, licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr)
30. [ETSI TR 103 619 (2020), stratégies de migration](https://etsi.org/deliver/etsi_tr/103600_103699/103619/01.01.01_60/tr_103619v010101p.pdf)
