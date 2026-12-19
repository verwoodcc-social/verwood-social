"""Read-only: how Facebook has the Page's recent posts set up (published, privacy, app), and the Page's own
settings. Prints no tokens."""
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kit import config as C  # noqa: E402
from kit.meta import Meta, MetaError  # noqa: E402

cfg = C.load(C.ROOT / "club.yml")
m = Meta(os.environ.get("META_TOKEN"), cfg["facebook"].get("page_id"))
m.resolve()
out = {}
def get(path, token=None, **p):
    try:
        return m._call("GET", path, token=token or m.page_token, **p)
    except MetaError as e:
        return {"error": str(e)}
out["page"] = get(m.page_id, fields="name,is_published,is_unclaimed,restrictions,verification_status,"
                                    "is_permanently_closed,link,followers_count,fan_count")
dt = get("debug_token", token=m.token, input_token=m.token)
d = dt.get("data", dt)
out["token"] = {k: d.get(k) for k in ("app_id", "application", "type", "is_valid", "expires_at", "scopes")} if isinstance(d, dict) else d
if isinstance(d, dict) and d.get("app_id"):
    out["app"] = get(d["app_id"], token=m.token, fields="name,link,category,namespace")
for edge in ("published_posts", "feed"):
    r = get(f"{m.page_id}/{edge}", fields="id,created_time,is_published,is_hidden,privacy,status_type,"
            "application{id,name},from{id,name},permalink_url,is_eligible_for_promotion,is_expired,"
            "message", limit=15)
    rows = r.get("data") if isinstance(r, dict) else None
    if rows is None:
        out[edge] = r
        continue
    for x in rows:
        x["message"] = (x.get("message") or "")[:50]
    out[edge] = rows
print("FB_CHECK " + json.dumps(out, indent=1))
