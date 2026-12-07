from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)
DB = "team.db"

MEMBERS = [
    ("Nandhini", "Frontend Developer", 1),
    ("Priya", "Backend Developer", 1),
    ("Anitha", "UI Designer", 0),
    ("Kavitha", "Project Manager", 1),
    ("Divya", "Tester", 0),
    ("Meena", "DevOps", 1),
    ("Sangeetha", "Data Analyst", 0),
    ("Revathi", "HR", 1),
]

def get_db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    con = get_db()
    con.execute("CREATE TABLE IF NOT EXISTS members (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, role TEXT, available INTEGER)")
    if con.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 0:
        con.executemany("INSERT INTO members (name, role, available) VALUES (?,?,?)", MEMBERS)
        con.commit()
    con.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/members")
def get_members():
    con = get_db()
    rows = con.execute("SELECT * FROM members").fetchall()
    con.close()
    return jsonify([{"id": r["id"], "name": r["name"], "role": r["role"], "available": bool(r["available"])} for r in rows])

@app.route("/members/<int:id>", methods=["PATCH"])
def update_member(id):
    data = request.get_json()
    if "available" not in data:
        return jsonify({"error": "available missing"}), 400
    con = get_db()
    cur = con.execute("UPDATE members SET available=? WHERE id=?", (1 if data["available"] else 0, id))
    con.commit()
    con.close()
    if cur.rowcount == 0:
        return jsonify({"error": "not found"}), 404
    return jsonify({"id": id, "available": data["available"]})

if __name__ == "__main__":
    app.run(debug=True)