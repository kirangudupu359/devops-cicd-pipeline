import os, tempfile, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.environ["DATABASE_PATH"]=tempfile.mktemp(suffix=".db")
from app import app
c=app.test_client()
def test_health(): assert c.get("/health").status_code==200
def test_add_complete_delete():
 c.post("/add",data={"title":"Learn Jenkins"})
 assert b"Learn Jenkins" in c.get("/").data
 c.post("/complete/1"); assert b"done" in c.get("/").data
 c.post("/delete/1"); assert b"Learn Jenkins" not in c.get("/").data
