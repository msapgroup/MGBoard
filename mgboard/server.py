"""Local development server for MGBoard. Not yet a production network service."""
import json, sqlite3, os, uuid
from pathlib import Path
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=Path(__file__).resolve().parent.parent
DB=Path(os.environ.get("MGBOARD_DB",str(ROOT/"data"/"mgboard.sqlite3")))
def connect():
    DB.parent.mkdir(parents=True,exist_ok=True)
    c=sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
    c.execute("CREATE TABLE IF NOT EXISTS versions (id INTEGER PRIMARY KEY AUTOINCREMENT, revision TEXT UNIQUE NOT NULL, created TEXT NOT NULL, scenes TEXT NOT NULL, restored_from TEXT)")
    return c
def read(key,default):
    with connect() as c:
        row=c.execute("SELECT value FROM state WHERE key=?",(key,)).fetchone()
        return json.loads(row[0]) if row else default
def save(key,value):
    with connect() as c:
        c.execute("INSERT INTO state VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",(key,json.dumps(value)))
def templates():
    return json.loads((ROOT/"templates/builtin.json").read_text())["templates"]
def validate(scenes):
    if not isinstance(scenes,list) or len(scenes)>500: raise ValueError("Invalid scene list")
    ids=set()
    for s in scenes:
        if not isinstance(s,dict): raise ValueError("Invalid scene")
        if not isinstance(s.get("id"),str) or s["id"] in ids: raise ValueError("Invalid scene ID")
        ids.add(s["id"])
        if not isinstance(s.get("name"),str) or not s["name"].strip() or len(s["name"])>150: raise ValueError("Enter a scene name")
        if type(s.get("duration")) is not int or not 1<=s["duration"]<=86400: raise ValueError("Choose a duration from 1 to 86400 seconds")
        if type(s.get("enabled")) is not bool: raise ValueError("Invalid rotation setting")
        if s.get("template") not in {t["id"] for t in templates()}: raise ValueError("Choose a valid template")
    return scenes
def activate(c, scenes, restored_from=None):
    scenes=validate(scenes)
    revision=str(uuid.uuid4())
    live={"revision":revision,"scenes":[s for s in scenes if s["enabled"]]}
    c.execute("INSERT INTO versions(revision,created,scenes,restored_from) VALUES (?,?,?,?)",
              (revision,datetime.now(timezone.utc).isoformat(),json.dumps(scenes),restored_from))
    c.execute("INSERT INTO state VALUES ('live',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",(json.dumps(live),))
    return live

def publish():
    with connect() as c:
        c.execute("BEGIN IMMEDIATE")
        row=c.execute("SELECT value FROM state WHERE key='draft'").fetchone()
        return activate(c,json.loads(row[0]) if row else [])

def history():
    with connect() as c:
        rows=c.execute("SELECT revision,created,scenes,restored_from FROM versions ORDER BY id DESC").fetchall()
        return [{"revision":r,"created":d,"scenes":json.loads(s),"restored_from":p} for r,d,s,p in rows]

def restore(revision, expected_revision):
    if not isinstance(revision,str) or not isinstance(expected_revision,str):
        raise ValueError("Choose a saved version")
    with connect() as c:
        c.execute("BEGIN IMMEDIATE")
        current=c.execute("SELECT value FROM state WHERE key='live'").fetchone()
        if not current or json.loads(current[0])["revision"]!=expected_revision:
            raise ValueError("The live version changed. Refresh and try again.")
        row=c.execute("SELECT scenes FROM versions WHERE revision=?",(revision,)).fetchone()
        if not row: raise ValueError("Saved version not found")
        # Keep the independent editing draft untouched. Restore is itself a new revision.
        return activate(c,json.loads(row[0]),revision)

class Handler(BaseHTTPRequestHandler):
    def reply(self,body,status=200,kind="application/json"):
        if kind=="application/json": body=json.dumps(body).encode()
        self.send_response(status);self.send_header("Content-Type",kind);self.send_header("Content-Length",str(len(body)));self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff");self.send_header("Content-Security-Policy","default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; frame-ancestors 'none'");self.end_headers();self.wfile.write(body)
    def do_GET(self):
        routes={"/":"index.html","/display":"display.html","/app.js":"app.js","/player.js":"player.js","/style.css":"style.css"}
        if self.path in routes:
            p=ROOT/"web"/routes[self.path]
            self.reply(p.read_bytes(),kind={"html":"text/html; charset=utf-8","js":"text/javascript; charset=utf-8","css":"text/css; charset=utf-8"}[p.suffix[1:]])
        elif self.path=="/api/templates": self.reply(templates())
        elif self.path=="/api/draft": self.reply(read("draft",[]))
        elif self.path=="/api/history": self.reply(history())
        elif self.path=="/api/live": self.reply(read("live",{"revision":"initial","scenes":[]}))
        else: self.reply({"error":"Not found"},404)
    def do_POST(self):
        # Loopback-only prototype; reject browser cross-origin writes.
        if self.headers.get("Host") not in ("127.0.0.1:8080","localhost:8080") or self.headers.get("Origin") not in (None,"http://127.0.0.1:8080","http://localhost:8080"):
            self.reply({"error":"Local access only"},403);return
        try:
            n=int(self.headers.get("Content-Length","0"))
            if n<0 or n>1048576: raise ValueError("Request too large")
            if self.headers.get_content_type()!="application/json": raise ValueError("JSON required")
            data=json.loads(self.rfile.read(n))
            if self.path=="/api/draft": save("draft",validate(data));self.reply({"saved":True})
            elif self.path=="/api/publish": self.reply(publish())
            elif self.path=="/api/restore":
                if not isinstance(data,dict): raise ValueError("Choose a saved version")
                self.reply(restore(data.get("revision"),data.get("expected_revision")))
            else: self.reply({"error":"Not found"},404)
        except (ValueError,TypeError,KeyError) as e: self.reply({"error":str(e)},400)
if __name__=="__main__":
    print("MGBoard development preview: http://127.0.0.1:8080")
    ThreadingHTTPServer(("127.0.0.1",8080),Handler).serve_forever()
