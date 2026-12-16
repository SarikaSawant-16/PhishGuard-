import csv, io, json, sqlite3
from pathlib import Path
from flask import Flask, Response, jsonify, render_template, request
from detector import analyze

BASE = Path(__file__).parent
DB = BASE / "phishguard.db"
app = Flask(__name__)

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    con = db()
    with con:
        con.execute("CREATE TABLE IF NOT EXISTS domains (domain TEXT PRIMARY KEY)")
        con.execute("""CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT, url TEXT, score INTEGER,
            verdict TEXT, reasons TEXT, scanned_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
        lines = (BASE / "domains.txt").read_text().splitlines()
        con.executemany("INSERT OR IGNORE INTO domains VALUES (?)",
                        [(l.strip().lower(),) for l in lines if l.strip() and not l.startswith("#")])
    con.close()

def query(sql, args=()):
    con = db()
    with con:
        rows = [dict(r) for r in con.execute(sql, args).fetchall()]
    con.close()
    return rows

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/learn")
def learn():
    return render_template("learn.html")

@app.get("/quiz")
def quiz():
    return render_template("quiz.html")

@app.get("/tips")
def tips():
    return render_template("tips.html")

@app.post("/api/scan")
def scan():
    data = request.get_json(silent=True) or {}
    url = str(data.get("url", "")).strip()
    if not url or len(url) > 2048:
        return jsonify(error="Enter a URL of up to 2048 characters."), 400
    blocked = {r["domain"] for r in query("SELECT domain FROM domains")}
    try:
        result = analyze(url, blocked)
    except ValueError:
        return jsonify(error="That is not a valid web address."), 400
    query("INSERT INTO scans (url, score, verdict, reasons) VALUES (?,?,?,?)",
          (url, result["score"], result["verdict"], json.dumps(result["reasons"])))
    return jsonify(result)

@app.get("/api/history")
def history():
    return jsonify(query("SELECT id,url,score,verdict,scanned_at FROM scans ORDER BY id DESC LIMIT 50"))

@app.get("/api/stats")
def stats():
    out = {"Total": 0, "Safe": 0, "Suspicious": 0, "Phishing": 0}
    for r in query("SELECT verdict, COUNT(*) n FROM scans GROUP BY verdict"):
        out[r["verdict"]] = r["n"]
        out["Total"] += r["n"]
    return jsonify(out)

@app.get("/export.csv")
def export():
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["ID", "URL", "Score", "Verdict", "Reasons", "Scanned at (UTC)"])
    for r in query("SELECT * FROM scans ORDER BY id"):
        url = r["url"]
        if url.startswith(("=", "+", "-", "@")):  # stop spreadsheet formula injection
            url = "'" + url
        w.writerow([r["id"], url, r["score"], r["verdict"],
                    "; ".join(json.loads(r["reasons"])), r["scanned_at"]])
    return Response(buf.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=phishguard_report.csv"})

init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
