import json
from flask import Flask, render_template, request, flash
from knowledge_base import load_kb, save_kb, validate
from inference_engine import forward_chain, rank_damages

app = Flask(__name__)
app.secret_key = "ganti-kunci-ini"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/informasi")
def info():
    return render_template("info.html")

@app.route("/diagnosis", methods=["GET", "POST"])
def diagnosis():
    kb = load_kb()
    if request.method == "POST":
        chosen = [g for g in request.form.getlist("gejala") if g in kb["symptoms"]]
        if not chosen:
            flash("Pilih minimal satu gejala terlebih dahulu.")
            return render_template("diagnosis.html", kb=kb, chosen=[])
        wm, trace, pending = forward_chain(kb, chosen)
        return render_template("result.html", kb=kb, chosen=chosen,
                               ranking=rank_damages(kb, wm), trace=trace, pending=pending)
    return render_template("diagnosis.html", kb=kb, chosen=[])

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        text = request.form["kb"]
        try:
            data = json.loads(text); validate(data); save_kb(data)
            flash("Basis pengetahuan tersimpan.")
        except Exception as e:
            flash(f"Gagal menyimpan: {e}")
    else:
        text = json.dumps(load_kb(), indent=2, ensure_ascii=False)
    return render_template("admin.html", text=text)

if __name__ == "__main__":
    app.run(debug=True)
