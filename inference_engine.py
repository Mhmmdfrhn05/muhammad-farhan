"""Inference Engine: Forward Chaining + Certainty Factor."""

def combine_cf(old, new):
    """Kombinasi CF dua aturan yang menghasilkan kesimpulan sama."""
    return old + new * (1 - old)

def forward_chain(kb, symptoms):
    wm = {s: 1.0 for s in symptoms}      # Working Memory: kode -> CF
    fired, trace = set(), []
    changed = True
    while changed:                        # ulangi selama ada fakta baru
        changed = False
        for r in kb["rules"]:
            if r["id"] in fired or not all(c in wm for c in r["if"]):
                continue                  # pencocokan: semua kondisi harus ada
            cf = min(wm[c] for c in r["if"]) * r["cf"]
            old = wm.get(r["then"])
            wm[r["then"]] = cf if old is None else combine_cf(old, cf)
            fired.add(r["id"]); changed = True
            trace.append({"rule": r, "cf_rule": round(cf, 3),
                          "cf_total": round(wm[r["then"]], 3), "baru": old is None})
    pending = [{"rule": r, "kurang": [c for c in r["if"] if c not in wm]}
               for r in kb["rules"] if r["id"] not in fired]
    return wm, trace, pending

def rank_damages(kb, wm):
    res = [(p, wm[p]) for p in kb["damages"] if p in wm]
    return sorted(res, key=lambda x: -x[1])
