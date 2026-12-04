import base64, json, os, subprocess, urllib.request, urllib.error, sys

REPO = "shcho-hub/daily-security-briefing"
API = "https://api.github.com"
token = subprocess.check_output(["gh", "auth", "token"]).decode().strip()

def call(method, path, body=None, raw=False):
    url = API + path
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "pickle-agent")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            txt = r.read().decode()
            return r.status, (txt if raw else json.loads(txt))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:800]

st, ref = call("GET", f"/repos/{REPO}/git/ref/heads/main")
print("ref", st, ref if st != 200 else ref["object"]["sha"])
if st != 200:
    sys.exit("cannot read ref")
base = ref["object"]["sha"]

st, commit = call("GET", f"/repos/{REPO}/git/commits/{base}")
print("commit", st, commit.get("tree", {}).get("sha") if st == 200 else commit)
if st != 200:
    sys.exit("cannot read commit")
base_tree = commit["tree"]["sha"]

files = {
    "data/2026-12-03.json": open("data/2026-12-03.json", "rb").read(),
    "data/index.json": open("data/index.json", "rb").read(),
}
entries = []
for path, content in files.items():
    st, blob = call("POST", f"/repos/{REPO}/git/blobs", {"content": base64.b64encode(content).decode(), "encoding": "base64"})
    print("blob", path, st, blob.get("sha") if st == 201 else blob)
    if st != 201:
        sys.exit("blob failed")
    entries.append({"path": path, "mode": "100644", "type": "blob", "sha": blob["sha"]})

st, tree = call("POST", f"/repos/{REPO}/git/trees", {"base_tree": base_tree, "tree": entries})
print("tree", st, tree.get("sha") if st == 201 else tree)
if st != 201:
    sys.exit("tree failed")

msg = ("🛡️ 아침 보안 동향: 자율 AI 에이전트의 퍼플렉시티 공격·AI 침투도구 ISP 침해·"
       "액센츄어·폭스콘 랜섬웨어 침해 인정·Django4Shell(CVE-2026-124827) + "
       "pCloud·옥토퍼스·고영 후속·올리브영·교계 확산")
author = {"name": "shcho-hub", "email": "shcho-hub@users.noreply.github.com"}
st, newc = call("POST", f"/repos/{REPO}/git/commits", {"message": msg, "tree": tree["sha"], "parents": [base], "author": author, "committer": author})
print("commit", st, newc.get("sha") if st == 201 else newc)
if st != 201:
    sys.exit("commit failed")

st, upd = call("PATCH", f"/repos/{REPO}/git/refs/heads/main", {"sha": newc["sha"], "force": False})
print("ref-update", st, upd.get("object", {}).get("sha") if st == 200 else upd)
