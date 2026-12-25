"""Index des mécanismes, à partir des seuls manifestes et de la taxonomie."""
if __package__:
    from .audit_manifests import FLOWS, LEVELS, ROOT, atomic_write, budget, encode_json, read_json, require
else:
    from audit_manifests import FLOWS, LEVELS, ROOT, atomic_write, budget, encode_json, read_json, require


def export(root=ROOT):
    themes = root / "themes"
    index = {}
    for entry in read_json(themes / "taxonomy.json")["themes"]:
        tid = entry["id"]
        manifest = read_json(themes / tid / "manifest.json")
        require(tid == manifest["theme_id"] and tid not in index, f"Thème incohérent ou répété · {tid}")
        rows = index[tid] = []
        for v in manifest["variantes"]:
            impact = v["impact_budgetaire_annuel_mdeur"]
            balance = budget({k: {n: impact[f"{k}_{n}"] for n in LEVELS} for k in FLOWS})["solde_net"]
            require(balance["central"] == impact["solde_net_central"], f"Solde incohérent · {v['id']}")
            rows.append({
                **{k: v[k] for k in ("id", "nom", "axe_strategique", "vision_directrice")},
                "mecanismes": [m["nom"] for m in v["mecanismes_concrets"]],
                "solde_net": balance,
            })
        require(len(rows) == len({row["id"] for row in rows}) == 4, f"Variantes incorrectes · {tid}")
    require(len(index) == 18, "18 thèmes attendus")
    return index


if __name__ == "__main__":
    data = export()
    atomic_write(ROOT / "politique/sources/variantes_compact.json", encode_json(data))
    print(f"{len(data)} thèmes · {sum(map(len, data.values()))} variantes · Md€ constants 2026/an à 5 ans")
