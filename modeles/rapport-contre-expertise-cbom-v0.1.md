---
title: "Modèle de rapport de contre-expertise d'inventaire cryptographique (CBOM)"
version: "0.1"
date: 2026-12-06
author: post-quantique.fr
license: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/deed.fr)
source: https://cbom.fr/protocole#9-modele-de-rapport-signe
lang: fr
---

# Rapport de contre-expertise d'inventaire cryptographique

> Modèle vierge, protocole cbom.fr v0.1. Remplacer chaque [crochet]. Un exemple rempli, pour une entreprise fictive, est publié sur https://cbom.fr/exemple-de-rapport

## 1. Identification

| Élément | Valeur |
|---|---|
| Commanditaire | [raison sociale, adresse] |
| Contre-expert | [nom, qualité, coordonnées] |
| Référence du rapport | [CE-AAAA-nnn] |
| Dates de la mission | [du … au …] |
| Date d'émission | [date] |
| Protocole appliqué | Protocole ouvert de contre-expertise d'inventaire cryptographique (CBOM), version 0.1, https://cbom.fr/protocole |

## 2. Objet et périmètre

- Fiche de périmètre : [référence], validée le [date] par [nom].
- Unités inventoriées : [liste].
- Exclusions et motifs : [liste].
- Référentiels de classification : [ANSSI, NSA 12/2026, CNSA 2.0, PCI DSS…].

## 3. Pièces examinées

| Pièce | Référence | Empreinte SHA-256 |
|---|---|---|
| CBOM | [nom du fichier, version, serialNumber] | [empreinte] |
| Manifeste des preuves | MANIFEST.sha256 | [empreinte] |
| Matrice de couverture | [nom du fichier] | [empreinte] |
| Registre de preuves | [nom du fichier] | [empreinte] |

## 4. Avis

[Favorable / Favorable avec réserves / Défavorable]

« [Formulation selon le § 9.2 du protocole.] »

## 5. Méthode

- Niveau de confiance : [95 %] ; taux d'écart tolérable : [5 %].
- Graine du tirage : SHA-256 du CBOM « [empreinte] » + valeur « [valeur] » choisie le [date].
- Outils de recollecte : [liste, avec versions].
- Cas témoins placés : [nombre], le [date], avec l'accord de [nom].

| Strate | Occurrences (N) | Tirées (n) | Contrôle |
|---|---|---|---|
| S1 Points d'accès réseau | [N] | [n] | [sondage / exhaustif] |
| S2 Certificats et PKI | [N] | [n] | |
| S3 Code et dépendances | [N] | [n] | |
| S4 Conteneurs et hôtes | [N] | [n] | |
| S5 Clés (KMS, HSM, fichiers) | [N] | [n] | |
| S6 OT et firmware | [N] | [n] | |
| S7 Entrées déclaratives | [N] | [n] | |

## 6. Résultats d'exactitude

| Strate | n | E1 | E2 | E3 | Borne supérieure (E1 + E2) |
|---|---|---|---|---|---|
| [S…] | [n] | [0] | [0] | [0] | [x %] |

## 7. Résultats d'exhaustivité

- Collecte indépendante : [nombre d'actifs tirés par strate, nombre retrouvés dans le CBOM].
- Cas témoins : [retrouvés / placés], [détail des cas manqués].
- Matrice de couverture : [cases non couvertes et justification].

## 8. Écarts

| Identifiant | Gravité | Strate | Entrée ou actif | Constat | Preuve | Correction |
|---|---|---|---|---|---|---|
| ECT-01 | [E1/E2/E3] | [S…] | [bom-ref ou actif] | [constat] | [EV-… / pièce] | [corrigé le … et vérifié / non corrigé] |

## 9. Synthèse de classification

| Classe | Occurrences |
|---|---|
| QV vulnérable au quantique | [n] |
| HYB hybride | [n] |
| PQC post-quantique | [n] |
| SYM symétrique ou hachage | [n] |
| OBS obsolète | [n] |
| IND indéterminé | [n] |

Signalements : [C256 : n ; RACINE-FAIBLE : n ; REPLI-CLASSIQUE : n ; NON-MAJ : n ; ANNONCE-SEUL : n]. Entrées déclaratives : [n].

## 10. Priorités

- P1 : [liste des actifs, avec x, y et motif].
- P2 : [n] ; P3 : [n] ; P4 : [n].

## 11. Limites

[Ce qui n'a pas été couvert, et pourquoi. Rappel : ce rapport n'est ni une certification, ni une qualification ANSSI, ni une garantie d'exhaustivité.]

## 12. Déclaration d'indépendance et signature

Le contre-expert déclare n'avoir produit ni tout ou partie de l'inventaire examiné ni son outillage principal, et [n'avoir aucun lien / avoir les liens suivants] avec l'équipe d'inventaire, les éditeurs des outils utilisés ou les fournisseurs du périmètre.

Signature : [nom], le [date]. Rapport signé en Ed25519 et ML-DSA-65 (signatures détachées sur le PDF) ; empreinte SHA-256 publiée sur https://cbom.fr/verifier
