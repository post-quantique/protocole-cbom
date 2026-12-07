#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Évaluation du banc d'essai cbom.fr v0.1 : rappel et précision par outil.

Unité de mesure : le couple (fichier, famille). Une famille est déduite du libellé
de chaque constat par les règles FAMILLES ci-dessous (publiques et identiques pour
tous les outils). Un constat qui ne correspond à aucune famille de la nomenclature
(MGF1, générateur d'aléa, clé sans algorithme...) est compté « hors nomenclature » :
ni vrai ni faux positif.

Usage : python3 -I benchmark/evaluer.py   (lit benchmark/resultats/, écrit resultats-v0.1.json)
Licence CC BY 4.0, post-quantique.fr, cbom.fr.
"""
import json
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
CORPUS = ICI / "corpus"
RES = ICI / "resultats"

# Ordre important : les hybrides d'abord (leur texte est retiré avant les règles suivantes).
FAMILLES = [
    ("X25519MLKEM768", r"X25519\s*-?\s*MLKEM\s*-?\s*768"),
    ("MLKEM768X25519-SSH", r"MLKEM768X25519"),
    ("ML-KEM", r"ML-?KEM|KYBER|MLKEM"),
    ("ML-DSA", r"ML-?DSA|DILITHIUM|MLDSA"),
    ("Ed25519", r"ED25519|EDDSA"),
    ("X25519", r"X25519|CURVE25519|\bXDH\b"),
    ("EC", r"ECDSA|ECDHE?|SECP256R1|\bP-?256\b|PRIME256V1|\bEC\b|ID-ECPUBLICKEY|ELLIPTIC\.P256|EC-SECP"),
    ("RSA", r"RSA"),
    ("AES", r"AES"),
    ("SHA-2", r"SHA-?2\b|SHA-?(224|256|384|512)"),
    ("HMAC", r"HMAC"),
    ("TLS", r"\bTLS"),
    ("SSH", r"\bSSH\b"),
]
PARAMS = {"RSA": r"2048", "EC": r"P-?256|SECP256R1|PRIME256V1", "ML-KEM": r"768", "ML-DSA": r"65",
          "AES": r"256"}
PARAMS_FAUX = {"AES": r"\b128\b"}


def familles(texte):
    t = texte.upper()
    out = []
    for fam, rx in FAMILLES:
        if re.search(rx, t):
            out.append(fam)
            t = re.sub(rx, " ", t)
    return out


def relatif(loc):
    loc = loc.replace("\\", "/")
    if "corpus/" in loc:
        loc = loc.split("corpus/", 1)[1]
    return loc.lstrip("./")


def constats_cyclonedx(path):
    """Constats d'un CBOM CycloneDX : (fichier, libellé)."""
    d = json.loads(path.read_text(encoding="utf-8"))
    out = []
    for c in d.get("components", []):
        cp = c.get("cryptoProperties") or {}
        ap = cp.get("algorithmProperties") or {}
        pp = cp.get("protocolProperties") or {}
        lab = " ".join(str(x) for x in (c.get("name", ""), ap.get("parameterSetIdentifier", ""),
                                         ap.get("curve", ""), ap.get("ellipticCurve", ""),
                                         ap.get("algorithmFamily", ""), pp.get("type", ""),
                                         pp.get("version", "")) if x)
        # propriétés de configuration (ex. theia:openssl:CipherString sur un composant « file »)
        for p in c.get("properties", []) or []:
            if str(p.get("name", "")).startswith("theia:openssl:"):
                lab += " " + str(p.get("value", ""))
        if c.get("type") not in ("cryptographic-asset", "file"):
            continue
        if cp.get("assetType") == "related-crypto-material" and not ap:
            # une clé est rattachée à une famille par son nom (RSA-2048, ECDSA...) si le nom en porte une
            pass
        for o in (c.get("evidence") or {}).get("occurrences", []) or []:
            out.append((relatif(o.get("location", "")), lab))
    return out


def constats_semgrep(path):
    d = json.loads(path.read_text(encoding="utf-8"))
    out = []
    for r in d.get("results", []):
        f = relatif(r["path"])
        lignes = (CORPUS / f).read_text(encoding="utf-8").splitlines()
        code = " ".join(lignes[r["start"]["line"] - 1:r["end"]["line"]])
        out.append((f, code))
    return out


def evaluer(outil, constats, verite, perimetre):
    attendus = {(f, fam) for f, fams in verite["attendus"].items() for fam in fams}
    trouves, hors = {}, 0
    for f, lab in constats:
        fams = familles(lab)
        if not fams:
            hors += 1
            continue
        for fam in fams:
            trouves.setdefault((f, fam), []).append(lab)
    vp = sorted(k for k in trouves if k in attendus)
    fp = sorted(k for k in trouves if k not in attendus)
    fn = sorted(attendus - set(trouves))
    att_p = {k for k in attendus if k[0] in perimetre}
    vp_p = [k for k in vp if k[0] in perimetre]
    # exactitude des paramètres
    p_ok, p_faux, p_absent = [], [], []
    for (f, fam) in vp:
        if fam not in PARAMS:
            continue
        labs = " ".join(trouves[(f, fam)]).upper()
        ok = re.search(PARAMS[fam], labs)
        faux = fam in PARAMS_FAUX and re.search(PARAMS_FAUX[fam], labs)
        if ok and not faux:
            p_ok.append([f, fam])
        elif faux:
            p_faux.append([f, fam])
        else:
            p_absent.append([f, fam])
    ratio = lambda a, b: round(a / b, 3) if b else None
    return {
        "outil": outil,
        "constats_bruts": len(constats),
        "hors_nomenclature": hors,
        "vrais_positifs": len(vp), "faux_positifs": len(fp), "manques": len(fn),
        "rappel_global": ratio(len(vp), len(attendus)),
        "rappel_perimetre": ratio(len(vp_p), len(att_p)),
        "vp_perimetre": len(vp_p),
        "attendus_perimetre": len(att_p),
        "precision": ratio(len(vp), len(vp) + len(fp)),
        "parametres": {"exacts": p_ok, "errones": p_faux, "absents": p_absent},
        "detail_vp": [list(k) for k in vp], "detail_fp": [list(k) for k in fp], "detail_manques": [list(k) for k in fn],
    }


def main():
    verite = json.loads((ICI / "verite-terrain.json").read_text(encoding="utf-8"))
    cat = verite["categories"]
    runs = json.loads((ICI / "executions.json").read_text(encoding="utf-8"))
    resultats = []
    for r in runs["outils"]:
        if r.get("statut") != "teste" or r.get("type") != "corpus":
            resultats.append({**r})
            continue
        f = RES / r["fichier"]
        constats = constats_semgrep(f) if r["format"] == "semgrep" else constats_cyclonedx(f)
        perimetre = set()
        for c in r["perimetre"]:
            perimetre |= set(cat[c])
        ev = evaluer(r["nom"], constats, verite, perimetre)
        resultats.append({**r, "mesures": ev})
    # résultats réseau (pqcscan) lus dans les sorties brutes
    for r in runs.get("reseau", []):
        for cas in r.get("cas", []):
            d = json.loads((RES / cas["fichier"]).read_text(encoding="utf-8"))
            t = d["results"][0]["Tls"]
            cas["observe"] = {"pqc_supported": t["pqc_supported"], "hybrid_algos": t["hybrid_algos"],
                              "pqc_algos": t["pqc_algos"], "nonpqc_algos": t["nonpqc_algos"]}
            attendu_pq = "aucun" not in cas["attendu"]
            cas["conforme"] = (t["pqc_supported"] == attendu_pq)
    out = {"banc": "cbom.fr v0.1", "date": runs["date"], "corpus_attendus": verite["total_attendus"],
           "environnement": runs.get("environnement"),
           "regles_familles": [[a, b] for a, b in FAMILLES], "resultats": resultats,
           "reseau": runs.get("reseau", [])}
    (ICI / "resultats-v0.1.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in resultats:
        m = r.get("mesures")
        if m:
            print(f"{r['nom']:28} VP={m['vrais_positifs']:2} FP={m['faux_positifs']:2} manqués={m['manques']:2} "
                  f"rappel={m['rappel_global']} (périmètre {m['rappel_perimetre']} sur {m['attendus_perimetre']}) "
                  f"précision={m['precision']} hors={m['hors_nomenclature']}")
            print("    FP:", m["detail_fp"])
            print("    params ok/faux/absents:", len(m["parametres"]["exacts"]), m["parametres"]["errones"], m["parametres"]["absents"])
        else:
            print(f"{r['nom']:28} {r['statut']}")


if __name__ == "__main__":
    main()
