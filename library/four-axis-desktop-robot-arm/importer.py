"""Bring a library entry's build.json into another build: every parameter, sketch, feature and body gets a prefix, so
several entries (or one entry twice) can live in one design and keep working from their own parameters."""
import json, re
NAME_KEYS = ("name", "body_name")
REF_KEYS = ("sketch", "path_sketch", "body", "face_body")
REF_LIST_KEYS = ("features", "bodies", "targets", "body_names", "participants")
def load(path, drop=("inspect.interference",)):
    return [k for k in json.load(open(path))["commands"] if k["command"] not in drop]
def namespace(cmds, pprefix, nprefix, overrides=None):
    params = [k["params"]["name"] for k in cmds if k["command"] == "parameters.add"]
    names = set()
    for k in cmds:
        p = k["params"]
        if k["command"] == "parameters.add": continue
        for key in NAME_KEYS:
            if isinstance(p.get(key), str): names.add(p[key])
        if isinstance(p.get("body_names"), list): names.update(p["body_names"])
    rx = re.compile(r"\b(" + "|".join(sorted(map(re.escape, params), key=len, reverse=True)) + r")\b") if params else None
    def ex(v):
        if isinstance(v, str): return rx.sub(lambda m: pprefix + m.group(1), v) if rx else v
        if isinstance(v, list): return [ex(x) for x in v]
        if isinstance(v, dict): return {a: ex(b) for a, b in v.items()}
        return v
    def nm(v): return nprefix + v if isinstance(v, str) and v in names else v
    out = []
    for k in cmds:
        p = dict(k["params"]); c = k["command"]
        if c == "parameters.add":
            p["name"] = pprefix + p["name"]; p["expression"] = ex(p["expression"])
            if overrides and k["params"]["name"] in overrides: p["expression"] = overrides[k["params"]["name"]]
            p.pop("favorite", None)
            out.append({"command": c, "params": p}); continue
        q = {}
        for key, v in p.items():
            if key in NAME_KEYS or key in REF_KEYS: q[key] = nm(v) if isinstance(v, str) else v
            elif key in REF_LIST_KEYS and isinstance(v, list): q[key] = [nm(x) for x in v]
            elif key in ("entity", "entities", "path", "center") and c.startswith("sketch") or key == "path": q[key] = v if key != "center" else ex(v)
            else: q[key] = ex(v)
        out.append({"command": c, "params": q})
    bodies = sorted({x for k in out for x in ([k["params"].get("body_name")] + (k["params"].get("body_names") or [])) if x})
    return out, bodies
