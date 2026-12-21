import os, sqlite3
from flask import Flask, request, redirect, url_for, render_template, jsonify, g
app=Flask(__name__)
DB=os.environ.get("DATABASE_PATH","data/tasks.db")
def db():
 if "db" not in g:
  os.makedirs(os.path.dirname(DB) or ".",exist_ok=True)
  g.db=sqlite3.connect(DB); g.db.row_factory=sqlite3.Row
  g.db.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,done INTEGER DEFAULT 0,created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
 return g.db
@app.teardown_appcontext
def close(e=None):
 d=g.pop("db",None)
 if d: d.close()
@app.route("/")
def index():
 tasks=db().execute("SELECT * FROM tasks ORDER BY done,id DESC").fetchall()
 return render_template("index.html",tasks=tasks,pending=[t for t in tasks if not t["done"]])
@app.route("/add",methods=["POST"])
def add():
 title=request.form.get("title","").strip()
 if title:
  d=db(); d.execute("INSERT INTO tasks(title) VALUES(?)",(title,)); d.commit()
 return redirect(url_for("index"))
@app.route("/complete/<int:id>",methods=["POST"])
def complete(id):
 d=db(); d.execute("UPDATE tasks SET done=1 WHERE id=?",(id,)); d.commit(); return redirect(url_for("index"))
@app.route("/delete/<int:id>",methods=["POST"])
def delete(id):
 d=db(); d.execute("DELETE FROM tasks WHERE id=?",(id,)); d.commit(); return redirect(url_for("index"))
@app.route("/health")
def health(): return jsonify(status="ok"),200
if __name__=="__main__": app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)))
