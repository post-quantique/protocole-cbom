---
title: "Exiger un CBOM de ses fournisseurs : clauses types et questionnaire"
version: "0.1"
date: 2026-12-06
author: post-quantique.fr
license: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/deed.fr)
source: https://cbom.fr/exiger-un-cbom-fournisseurs
lang: fr
---

# Exiger un CBOM de ses fournisseurs : clauses types et questionnaire

> Modèles indicatifs, version 0.1 du 6 décembre 2026, par post-quantique.fr (cbom.fr), sous licence CC BY 4.0.
> Ils ne constituent pas un conseil juridique : faites-les adapter et valider par votre direction juridique et vos achats.
> Les valeurs entre crochets sont des propositions à ajuster.

## Clauses types

### C1. Fourniture d'un CBOM

Le Titulaire fournit, à la livraison puis à chaque version majeure, un inventaire cryptographique (CBOM) au format CycloneDX 1.6 ou plus récent, en JSON, valide contre le schéma officiel de sa version. Le CBOM couvre le produit ou le service livré, y compris le firmware, les bibliothèques, les protocoles, les certificats, les clés et les services cloud associés. Il est mis à jour dans un délai de [30] jours après toute modification de la cryptographie.

### C2. Exactitude et preuves

Le Titulaire atteste que le CBOM est exact au jour de sa remise. Pour chaque entrée, il conserve les éléments qui l'établissent (sortie d'outil, extrait de configuration ou de code, documentation) et les communique sur demande. Les entrées qu'il ne peut pas vérifier lui-même sont signalées comme déclaratives.

### C3. Droit de contre-vérification

Le Client peut faire contre-vérifier le CBOM par sondage, par lui-même ou par un tiers indépendant tenu au secret, selon un protocole publié. Le Titulaire fournit l'accès raisonnable nécessaire et corrige les écarts constatés dans un délai de [60] jours.

### C4. Feuille de route post-quantique

Le Titulaire remet une feuille de route datée de migration vers la cryptographie post-quantique : algorithmes cibles (ML-KEM, ML-DSA, SLH-DSA ou équivalents normalisés), recours à l'hybridation, échéances par composant, cohérence avec l'objectif de l'ANSSI de migrer les systèmes sensibles d'ici fin 2030. Il informe le Client de tout retard.

### C5. Crypto-agilité

Le Titulaire garantit que les algorithmes cryptographiques du produit peuvent être remplacés par une mise à jour, sans remplacement du matériel, y compris pour la vérification des signatures de firmware et la racine de confiance. À défaut, il le déclare et indique la solution de remplacement et son coût.

### C6. Notification

Le Titulaire notifie au Client, dans un délai de [15] jours, toute vulnérabilité ou dépréciation affectant un algorithme, une bibliothèque ou un protocole cryptographique figurant dans le CBOM, avec les mesures prévues.

### C7. Confidentialité du CBOM

Le CBOM et ses pièces sont des informations confidentielles du Titulaire. Le Client les protège comme un rapport d'audit et ne les communique qu'aux personnes et prestataires qui en ont besoin, tenus au secret.

### C8. Sous-traitants

Le Titulaire impose des obligations équivalentes à ses propres fournisseurs de composants cryptographiques, de firmware et de services cloud, dans la mesure nécessaire pour respecter les clauses C1 à C6.


## Questionnaire fournisseur (30 questions)

Pour chaque question, la colonne « Réponse attendue » décrit une réponse satisfaisante et la colonne « Signal d'alerte » une réponse qui appelle une relance ou une réserve. Joignez les pièces demandées.

### A. Identification

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q01 | Quel produit, service et quelle version ce questionnaire couvre-t-il ? | Référence et version précises | Réponse globale pour toute une gamme |
| Q02 | Qui est responsable de la cryptographie du produit chez vous (nom, fonction) ? | Un responsable nommé | Aucun responsable identifié |
| Q03 | Quelles bibliothèques cryptographiques le produit embarque-t-il, et en quelles versions ? | Liste avec versions (OpenSSL 3.5, BoringSSL, wolfSSL…) | « Bibliothèques standard » sans détail |

### B. Inventaire cryptographique (CBOM)

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q04 | Pouvez-vous fournir un CBOM du produit ? | Oui, joint ou à une date donnée | Non, sans date |
| Q05 | Dans quel format et quelle version ? | CycloneDX 1.6 ou 1.7, JSON | Tableur ou format propriétaire seulement |
| Q06 | Quelles sources couvre-t-il (code, firmware, configurations, certificats, clés, services cloud) ? | Liste des sources et matrice de couverture | Une seule source, ou « tout » sans précision |
| Q07 | À quelle fréquence est-il régénéré ? | À chaque version, idéalement dans la chaîne de construction | Une fois, à la demande |
| Q08 | Chaque entrée renvoie-t-elle à une preuve (sortie d'outil, ligne de code, configuration) ? | Oui, conservée et communicable | Non |
| Q09 | Acceptez-vous une contre-vérification par sondage, par un tiers tenu au secret ? | Oui | Refus |

### C. Algorithmes et protocoles

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q10 | Quels algorithmes à clé publique le produit utilise-t-il, avec leurs tailles et courbes ? | Liste complète (RSA-3072, ECDSA P-384, ML-KEM-768…) | « Chiffrement fort » sans nom |
| Q11 | Le produit utilise-t-il des courbes de 256 bits (P-256, X25519, Ed25519) ? Pour quels usages ? | Usages identifiés et plan de remplacement | Usage non identifié, notamment pour des racines ou des signatures durables |
| Q12 | TLS 1.3 est-il pris en charge, et le groupe hybride X25519MLKEM768 est-il proposé ou prévu ? | Oui, avec la version qui l'apporte | TLS 1.2 seulement, sans plan |
| Q13 | Pour SSH et les VPN, quels échanges de clés post-quantiques ou hybrides sont pris en charge ? | mlkem768x25519-sha256 ; IKEv2 avec ML-KEM (feuille de route) | Aucun et aucune date |
| Q14 | Des algorithmes obsolètes restent-ils activés (SHA-1, 3DES, RC4, RSA de moins de 2 048 bits) ? | Non, ou désactivables | Oui, non désactivables |

### D. PKI, certificats et clés

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q15 | Quels certificats le produit embarque-t-il ou utilise-t-il, signés avec quels algorithmes ? | Liste avec algorithmes et dates d'expiration | Certificats embarqués inconnus |
| Q16 | Les certificats et clés peuvent-ils être remplacés par le client ? | Oui, procédure documentée | Non, ou seulement par le fabricant |
| Q17 | Où sont générées et stockées les clés privées (HSM, TPM, élément sécurisé, logiciel) ? | Mécanisme précisé | Clés identiques sur tous les exemplaires |
| Q18 | Le produit peut-il utiliser des certificats ML-DSA ou composites ? | Oui, ou date prévue | Aucun plan |

### E. Firmware et matériel

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q19 | Avec quel algorithme et quelle taille de clé les mises à jour de firmware sont-elles signées ? | Algorithme précis ; LMS, XMSS ou ML-DSA prévus | Signature absente ou inconnue |
| Q20 | Où est stockée la clé de vérification du démarrage sécurisé, et peut-elle être changée sur site ? | Oui, par une mise à jour authentifiée | Gravée en mémoire OTP, non remplaçable |
| Q21 | Le matériel actuel pourra-t-il vérifier des signatures post-quantiques (taille, mémoire, temps de démarrage) ? | Oui, ou limites documentées | Non évalué |
| Q22 | Quelle est la durée de support et de mise à jour prévue pour ce produit ? | Date de fin de support | Non communiquée |

### F. Feuille de route post-quantique

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q23 | Disposez-vous d'une feuille de route post-quantique datée pour ce produit ? | Oui, jointe | Non |
| Q24 | Est-elle compatible avec l'objectif de l'ANSSI (systèmes sensibles migrés d'ici fin 2030) et, le cas échéant, avec CNSA 2.0 ? | Oui, avec les jalons | Non évaluée |
| Q25 | Recourez-vous à l'hybridation pour l'échange de clés et la signature ? | Oui, conformément aux recommandations de l'ANSSI | Algorithme post-quantique seul, sans justification |

### G. Crypto-agilité

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q26 | Un algorithme peut-il être remplacé par une mise à jour logicielle, sans changer le matériel ? | Oui, démontré | Non |
| Q27 | Les algorithmes sont-ils configurables par le client (liste des groupes, suites, tailles) ? | Oui | Codés en dur |
| Q28 | En combien de temps pouvez-vous livrer un correctif si un algorithme est déprécié ? | Délai engagé | Aucun engagement |

### H. Services cloud et SaaS

| N° | Question | Réponse attendue | Signal d'alerte |
|---|---|---|---|
| Q29 | Pour les services cloud associés, quelle cryptographie protège les données en transit et au repos (TLS, KMS, HSM) ? | Détail et preuves (configuration, attestation) | « Conforme aux standards » sans détail |
| Q30 | Vos propres fournisseurs critiques vous ont-ils remis un CBOM et une feuille de route post-quantique ? | Oui, avec leur périmètre | Non demandé |


---

Source : https://cbom.fr/exiger-un-cbom-fournisseurs (post-quantique.fr, cbom.fr). Contre-vérification d'un CBOM fournisseur : https://post-quantique.fr/offres/contre-expertise-cbom/
