#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verifier_cbom.py : contrôles d'un CBOM CycloneDX selon le protocole cbom.fr v0.1.

Licence CC BY 4.0, post-quantique.fr, cbom.fr.

  python3 verifier_cbom.py cbom.json [--schemas DOSSIER] [--manifeste MANIFEST.sha256]

--schemas    dossier contenant bom-1.6.schema.json (ou 1.7), spdx.schema.json,
             jsf-0.82.schema.json et cryptography-defs.schema.json, téléchargés depuis
             https://github.com/CycloneDX/specification/tree/master/schema
             (validation de schéma si le paquet Python « jsonschema » est installé)
--manifeste  fichier « sha256sum » des preuves : chaque empreinte citée doit y figurer

Code retour : 0 si aucun écart bloquant, 1 sinon.
"""
import argparse
import json
import sys
from pathlib import Path

REF_KEYS = {"signatureAlgorithmRef", "subjectPublicKeyRef", "algorithmRef", "attributedTo", "process"}
SECRET_TYPES = {"private-key", "secret-key", "password", "credential", "token", "shared-secret"}


def walk(node, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            yield path, k, v
            yield from walk(v, f"{path}/{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, f"{path}/{i}")


def schema_errors(doc, schemas):
    try:
        import jsonschema
        from referencing import Registry, Resource
    except ImportError:
        return None
    version = doc.get("specVersion", "1.6")
    main = json.loads((schemas / f"bom-{version}.schema.json").read_text(encoding="utf-8"))
    resources = []
    for f in schemas.glob("*.schema.json"):
        res = Resource.from_contents(json.loads(f.read_text(encoding="utf-8")))
        resources += [(f.name, res), (f"http://cyclonedx.org/schema/{f.name}", res)]
    validator = jsonschema.Draft7Validator(main, registry=Registry().with_resources(resources),
                                           format_checker=jsonschema.Draft7Validator.FORMAT_CHECKER)
    return [f"{'/'.join(map(str, e.absolute_path)) or '(racine)'} : {e.message[:160]}"
            for e in validator.iter_errors(doc)]


def main():
    ap = argparse.ArgumentParser(description="Contrôles d'un CBOM selon le protocole cbom.fr v0.1")
    ap.add_argument("cbom")
    ap.add_argument("--schemas", type=Path)
    ap.add_argument("--manifeste", type=Path)
    a = ap.parse_args()
    doc = json.loads(Path(a.cbom).read_text(encoding="utf-8"))
    bloquants, remarques = [], []

    if a.schemas:
        errs = schema_errors(doc, a.schemas)
        if errs is None:
            remarques.append("schéma non vérifié : paquet jsonschema absent")
        else:
            bloquants += [f"schéma : {e}" for e in errs]

    # 1. bom-ref uniques
    refs, seen = set(), set()
    for _p, k, v in walk(doc):
        if k == "bom-ref":
            if v in seen:
                bloquants.append(f"bom-ref en double : {v}")
            seen.add(v)
            refs.add(v)

    # 2. intégrité référentielle
    def check(ref, where):
        if ref not in refs:
            bloquants.append(f"référence cassée {where} -> {ref}")

    for path, k, v in walk(doc):
        if k in REF_KEYS and isinstance(v, str):
            check(v, f"{path}/{k}")
        if k in ("algorithms", "cryptoRefArray", "dependsOn", "provides", "assemblies") and isinstance(v, list):
            for r in v:
                if isinstance(r, str):
                    check(r, f"{path}/{k}")
    for d in doc.get("dependencies", []):
        check(d.get("ref"), "dependencies/ref")

    # 3. preuves et matériel secret
    manifeste = set()
    if a.manifeste:
        manifeste = {l.split()[0] for l in a.manifeste.read_text().splitlines() if l.strip()}
    n_assets = 0
    for c in doc.get("components", []):
        if c.get("type") != "cryptographic-asset":
            continue
        n_assets += 1
        props = {p.get("name"): p.get("value") for p in c.get("properties", [])}
        cp = c.get("cryptoProperties", {})
        ident = c.get("bom-ref", c.get("name"))
        rcm = cp.get("relatedCryptoMaterialProperties", {})
        if rcm.get("type") in SECRET_TYPES and "value" in rcm:
            bloquants.append(f"{ident} : valeur de matériel secret présente (interdit)")
        if cp.get("assetType") == "algorithm":
            continue  # définitions d'algorithmes : prouvées par les occurrences qui les référencent
        if not props.get("cbomfr:evidence:id") or not props.get("cbomfr:evidence:sha256"):
            bloquants.append(f"{ident} : aucune preuve brute référencée")
        elif manifeste and props["cbomfr:evidence:sha256"] not in manifeste:
            bloquants.append(f"{ident} : empreinte de preuve absente du manifeste")
        if not c.get("evidence", {}).get("occurrences"):
            remarques.append(f"{ident} : pas d'emplacement (evidence.occurrences)")
        if "cbomfr:classification" not in props and "cbomfr:classification:kex" not in props:
            remarques.append(f"{ident} : classification absente")

    print(f"CBOM : {a.cbom} (CycloneDX {doc.get('specVersion')}), {n_assets} actifs cryptographiques")
    for b in bloquants:
        print("ÉCART   ", b)
    for r in remarques:
        print("REMARQUE", r)
    print("Résultat :", "conforme" if not bloquants else f"{len(bloquants)} écart(s) bloquant(s)")
    return 1 if bloquants else 0


if __name__ == "__main__":
    sys.exit(main())
