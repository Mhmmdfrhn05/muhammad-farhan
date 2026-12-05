"""Knowledge Base: baca, simpan, dan validasi knowledge.json."""
import json, os
PATH = os.path.join(os.path.dirname(__file__), "knowledge.json")

def load_kb():
    with open(PATH, encoding="utf-8") as f:
        return json.load(f)

def save_kb(kb):
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(kb, f, indent=2, ensure_ascii=False)

def validate(kb):
    """Lempar ValueError bila struktur/rujukan salah."""
    for k in ("symptoms", "facts", "damages", "rules"):
        if k not in kb:
            raise ValueError(f"Bagian '{k}' tidak ada")
    known = set(kb["symptoms"]) | set(kb["facts"])
    ids = set()
    for r in kb["rules"]:
        rid = r.get("id")
        if not rid or rid in ids:
            raise ValueError(f"ID aturan kosong/ganda: {rid}")
        ids.add(rid)
        if not r.get("if"):
            raise ValueError(f"{rid}: kondisi IF kosong")
        for c in r["if"]:
            if c not in known:
                raise ValueError(f"{rid}: kode '{c}' tidak dikenal")
        if r.get("then") not in set(kb["facts"]) | set(kb["damages"]):
            raise ValueError(f"{rid}: THEN '{r.get('then')}' tidak dikenal")
        if not 0 < float(r.get("cf", -1)) <= 1:
            raise ValueError(f"{rid}: cf harus 0 < cf <= 1")
