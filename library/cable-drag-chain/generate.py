"""Writes build.json, exploded-build.json, the pose scripts and the subassembly scripts for cable-drag-chain.
Edit this, not those.

Identical printed links, each with two outer side plates at its back (a pivot hole and an arc slot) and two inner side
plates at its front (a snap pin and a stop peg), joined by a bar across the top and one across the bottom. The next
link's outer plates spring over this link's inner plates until the pins snap into their holes. Each peg rides in the
next link's slot: the slot's ends are the straight stop and the bend stop, so a link can turn only one way, and only by
th_s = 2 asin(pitch / (2 bend_r)), which holds the chain at its minimum bend radius. A Fixed Mount (a link's front half) and
a Moving Mount (a link's back half) carry M3 heat-set inserts for screws from the machine.

World: the chain runs along +X, Z up, the pivots on the X axis; link 1's back pivot at X 0. bend_r is measured to the
pivots' line. build.json is the straight pose with n_links links; poses/ holds the U-bend and the end-stop curl.
"""
import json, os, math
here = os.path.dirname(os.path.abspath(__file__))
PARAMS = []

def params(add):
    def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
    par("n_links", "8", "Links in the chain. Range 4 to 16.", unit="", favorite=True)
    par("cw", "20 mm", "Cable bundle width: the channel's width between the front plates. Range 10 to 40 mm.", favorite=True)
    par("pitch", "25 mm", "Link pitch, pivot to pivot. Range 22 to 32 mm.", favorite=True)
    par("bend_r", "50 mm", "Minimum bend radius, to the pivots' line. Range 40 to 100 mm.", favorite=True)
    par("side_c", "0.2 mm", "Gap between a link's front plates and the next link's back plates. Range 0.1 to 0.3 mm.")
    par("pin_c", "0.3 mm", "Diametral gap round each pin in its hole and each peg in its slot. Range 0.2 to 0.4 mm.")
    for n, e, cm in [
        ("chh", "12 mm", "Channel height between the bars."), ("tb", "2.5 mm", "Bar thickness."), ("ts", "2.5 mm", "Side plate thickness."),
        ("bw", "8 mm", "Bar width along the chain."), ("jl", "1.5 mm", "Half length of the joint where a link's back plates meet its front plates."),
        ("pin_d", "4 mm", "Snap pin diameter."), ("lead", "0.6 mm", "Pin's lead-in chamfer, so the back plates ride over it."),
        ("peg_d", "3 mm", "Stop peg diameter."), ("rs", "5.5 mm", "Stop peg's distance from the pivot."), ("mlen", "24 mm", "Mount length from its pivot."),
        ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_dp", "6.5 mm", "Insert hole depth: 5.7 mm insert and 0.8 mm."),
    ]: par(n, e, "Fixed constant: " + cm)
    for n, e, cm in [
        ("rr", "chh/2 + tb", "Side plates' half height, and the radius of their rounded ends."), ("xj", "pitch/2", "Where the back plates give way to the front plates."),
        ("yi", "cw/2", "Front plates' inner face."), ("yo", "cw/2 + ts", "Back plates' inner face."), ("ye", "cw/2 + 2*ts", "Back plates' outer face, the chain's half width."),
        ("th_s", "2*asin(pitch/(2*bend_r))", "Each joint's bend stop: the turn per link that puts the pivots on a circle of bend_r."),
        ("sw", "peg_d + pin_c", "Slot width."), ("ro", "rs + sw/2", "Slot's outer radius."), ("ri", "rs - sw/2", "Slot's inner radius."),
    ]: par(n, e, "Derived: " + cm)

def builder():
    c = []
    def add(cmd, **p): c.append({"command": cmd, "params": p})
    return c, add

def geometry(add):
    def ext_xz(name, y0, h, body=None, target=None, op="join"):
        if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
        else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
    def disc(name, cx, y0, h, body=None, target=None):
        add("sketch.create", plane="XZ", name=name, offset=y0); add("sketch.circle.center", center=[cx, "0 mm"], diameter="2*rr"); add("sketch.finish")
        ext_xz(name, y0, h, body, target)
    def rect(name, x0, x1, y0, h, target):
        add("sketch.create", plane="XZ", name=name, offset=y0); add("sketch.rectangle.two_point", p0=[x0, "-rr"], p1=[x1, "rr"]); add("sketch.finish")
        ext_xz(name, y0, h, None, target)
    BACK = {"R": "yo", "L": "-ye"}; FRONT = {"R": "yi", "L": "-(yo - side_c)"}
    def plate(prefix, body, kind, s, cx, x0, x1, new):
        """one side plate: a disc round the pivot (cx) and a strip from x0 to x1; back plates outside, front plates inside"""
        y0, h = (BACK[s], "ts") if kind == "Back" else (FRONT[s], "ts - side_c")
        add("sketch.create", plane="XZ", name=f"{prefix} {kind} Strip {s}", offset=y0)
        add("sketch.rectangle.two_point", p0=[x0, "-rr"], p1=[x1, "rr"]); add("sketch.finish")
        ext_xz(f"{prefix} {kind} Strip {s}", y0, h, body if new else None, body)
        disc(f"{prefix} {kind} Disc {s}", cx, y0, h, None, body)
    def hole_slot(prefix, body, cx):
        for s, y, d in (("R", "ye", [0, -1, 0]), ("L", "-ye", [0, 1, 0])):
            add("solid.hole", position=[cx, y, "0 mm"], diameter="pin_d + pin_c", depth="ts", type="simple", direction=d, name=f"{prefix} Pivot Hole {s}", targets=[body])
        for s, y0 in (("R", "yo"), ("L", "-ye")):
            # arc slot: the peg's path from straight down (the straight stop) round toward +X by th_s (the bend stop)
            n = f"{prefix} Stop Slot {s}"; add("sketch.create", plane="XZ", name=n, offset=y0)
            P_ = lambda r, a: [f"{cx} + ({r})*sin({a})", f"({r})*cos({a})"]
            add("sketch.arc.three_point", start=P_("ro", "0 deg"), end=P_("ro", "th_s"), through=P_("ro", "th_s/2"))
            add("sketch.arc.three_point", start=P_("ro", "th_s"), end=P_("ri", "th_s"),
                through=[f"{cx} + rs*sin(th_s) + sw/2*cos(th_s)", "rs*cos(th_s) - sw/2*sin(th_s)"])
            add("sketch.arc.three_point", start=P_("ri", "th_s"), end=P_("ri", "0 deg"), through=P_("ri", "th_s/2"))
            add("sketch.arc.three_point", start=P_("ri", "0 deg"), end=P_("ro", "0 deg"), through=[f"{cx} - sw/2", "rs"])
            add("sketch.finish"); ext_xz(n, y0, "ts", None, body, "cut")
    def pins(prefix, body, cx):
        for s, sg in (("R", 1), ("L", -1)):
            y0 = "yo - side_c" if sg > 0 else "-(yo - side_c)"; ytip = "ye - lead" if sg > 0 else "-(ye - lead)"
            add("solid.cylinder", base=[cx, y0, "0 mm"], axis=[0, sg, 0], height="ts + side_c - lead", diameter="pin_d", operation="join", targets=[body], name=f"{prefix} Pin {s}")
            add("solid.cone", base=[cx, ytip, "0 mm"], axis=[0, sg, 0], height="lead", diameter="pin_d", top_diameter="pin_d - 2*lead", operation="join", targets=[body], name=f"{prefix} Pin Lead-in {s}")
            add("solid.cylinder", base=[cx, y0, "-rs"], axis=[0, sg, 0], height="ts + side_c", diameter="peg_d", operation="join", targets=[body], name=f"{prefix} Peg {s}")
    return plate, hole_slot, pins, rect

def link(add, name):
    """one link at its own origin: back pivot at X 0, front pivot at X pitch; built so every piece joins one it touches"""
    plate, hole_slot, pins, rect = geometry(add)
    plate(name, name, "Back", "R", "0 mm", "0 mm", "xj + jl", True)
    rect(f"{name} Joint R", "xj - jl", "xj + jl", "yo - side_c", "side_c", name)   # closes the gap between back and front plates
    plate(name, name, "Front", "R", "pitch", "xj - jl", "pitch", False)
    for s, z in (("Top", "chh/2"), ("Bottom", "-(chh/2 + tb)")):
        add("sketch.create", plane="XY", name=f"{name} {s} Bar", offset=z)
        add("sketch.rectangle.two_point", p0=["xj - bw/2", "-ye"], p1=["xj + bw/2", "ye"]); add("sketch.finish")
        add("solid.extrude", sketch=f"{name} {s} Bar", distance="tb", operation="join", targets=[name], name=f"{name} {s} Bar")
    plate(name, name, "Back", "L", "0 mm", "0 mm", "xj + jl", False)
    rect(f"{name} Joint L", "xj - jl", "xj + jl", "-yo", "side_c", name)
    plate(name, name, "Front", "L", "pitch", "xj - jl", "pitch", False)
    pins(name, name, "pitch"); hole_slot(name, name, "0 mm")

def mounts(add, moving_at):
    plate, hole_slot, pins, rect = geometry(add)
    # Fixed Mount: a link's front half at pivot X 0, a block behind it with two inserts in its back face
    plate("Fixed Mount", "Fixed Mount", "Front", "R", "0 mm", "-mlen", "0 mm", True)
    add("sketch.create", plane="XZ", name="Fixed Mount Block", offset="-(yo - side_c)")
    add("sketch.rectangle.two_point", p0=["-mlen", "-rr"], p1=["-mlen + 10 mm", "rr"]); add("sketch.finish")
    add("solid.extrude", sketch="Fixed Mount Block", distance="2*(yo - side_c)", operation="join", targets=["Fixed Mount"], name="Fixed Mount Block")
    plate("Fixed Mount", "Fixed Mount", "Front", "L", "0 mm", "-mlen", "0 mm", False)
    pins("Fixed Mount", "Fixed Mount", "0 mm")
    for s, y in (("R", "yo - side_c - 3.5 mm"), ("L", "-(yo - side_c - 3.5 mm)")):
        add("solid.hole", position=["-mlen", y, "0 mm"], diameter="ins_hole", depth="ins_dp", type="simple", direction=[1, 0, 0], name=f"Fixed Mount Insert {s}", targets=["Fixed Mount"])
    add("body.print_face", body="Fixed Mount", point=[-19, 0, -8.5])
    # Moving Mount: a link's back half at its own X 0, a block ahead with two inserts in its front face; then moved
    plate("Moving Mount", "Moving Mount", "Back", "R", "0 mm", "0 mm", "mlen", True)
    add("sketch.create", plane="XZ", name="Moving Mount Block", offset="-ye")
    add("sketch.rectangle.two_point", p0=["mlen - 10 mm", "-rr"], p1=["mlen", "rr"]); add("sketch.finish")
    add("solid.extrude", sketch="Moving Mount Block", distance="2*ye", operation="join", targets=["Moving Mount"], name="Moving Mount Block")
    plate("Moving Mount", "Moving Mount", "Back", "L", "0 mm", "0 mm", "mlen", False)
    hole_slot("Moving Mount", "Moving Mount", "0 mm")
    for s, y in (("R", "ye - 3.5 mm"), ("L", "-(ye - 3.5 mm)")):
        add("solid.hole", position=["mlen", y, "0 mm"], diameter="ins_hole", depth="ins_dp", type="simple", direction=[-1, 0, 0], name=f"Moving Mount Insert {s}", targets=["Moving Mount"])
    add("body.print_face", body="Moving Mount", point=[19, 0, -8.5])
    moving_at()

# ---------- build.json: the straight pose, n_links links by a pattern
c, add = builder()
params(add); PARAMS = [k for k in c if k["command"] == "parameters.add"]
link(add, "Link 1")
add("body.print_face", body="Link 1", point=[13.5, 0, -8.5])
add("solid.pattern.rectangular", bodies=["Link 1"], dir1=[1, 0, 0], count1="n_links", spacing1="pitch", body_name_template="Link {i}", body_name_start=2, name="Links")
mounts(add, lambda: add("solid.move", bodies=["Moving Mount"], translate=["n_links*pitch", "0 mm", "0 mm"], name="Moving Mount to the chain's end"))
add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x += [{"command": "solid.move", "params": {"bodies": ["Fixed Mount"], "translate": [-25, 0, 0], "name": "Explode Fixed Mount"}},
      {"command": "solid.move", "params": {"bodies": ["Moving Mount"], "translate": [25, 0, 0], "name": "Explode Moving Mount"}}]
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)

# ---------- subassemblies: one link, and the two mounts at the defaults' places
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
s, sadd = builder(); params(sadd); link(sadd, "Link 1"); sadd("body.print_face", body="Link 1", point=[13.5, 0, -8.5])
json.dump({"commands": s}, open(os.path.join(here, "subassemblies", "link.build.json"), "w"), indent=1)
s, sadd = builder(); params(sadd); mounts(sadd, lambda: sadd("solid.move", bodies=["Moving Mount"], translate=["n_links*pitch", "0 mm", "0 mm"], name="Moving Mount to the chain's end"))
json.dump({"commands": s}, open(os.path.join(here, "subassemblies", "mounts.build.json"), "w"), indent=1)

# ---------- poses: each link built at its own origin, turned to its angle and moved to its back pivot
def posed(name, n, angles):
    """angles[k]: link k+1's absolute turn about +Y (positive bends down); pivots chain on from X 0"""
    p, padd = builder(); params(padd)
    padd("parameters.change", name="n_links", expression=str(n))
    for k in range(n):
        nm = f"Link {k+1}"; link(padd, nm)
        if angles[k] != "0 deg": padd("solid.move", bodies=[nm], origin=[0, 0, 0], axis=[0, 1, 0], angle=angles[k], name=f"{nm} Turn")
        if k: padd("solid.move", bodies=[nm], translate=[" + ".join(f"pitch*cos({a})" for a in angles[:k]), "0 mm", "-(" + " + ".join(f"pitch*sin({a})" for a in angles[:k]) + ")"], name=f"{nm} Place")
    end = [" + ".join(f"pitch*cos({a})" for a in angles), "0 mm", "-(" + " + ".join(f"pitch*sin({a})" for a in angles) + ")"]
    def mv():
        if angles[-1] != "0 deg": padd("solid.move", bodies=["Moving Mount"], origin=[0, 0, 0], axis=[0, 1, 0], angle=angles[-1], name="Moving Mount Turn")
        padd("solid.move", bodies=["Moving Mount"], translate=end, name="Moving Mount Place")
    mounts(padd, mv)
    os.makedirs(os.path.join(here, "poses"), exist_ok=True)
    json.dump({"commands": [k for k in p if k["command"] != "body.print_face"]}, open(os.path.join(here, "poses", f"{name}.build.json"), "w"), indent=1)
# U-bend at the defaults: 3 straight links, a half turn in m equal steps no larger than the stop, then the rest straight back
th_def = 2 * math.degrees(math.asin(25 / (2 * 50)))
m = math.ceil(180 / th_def - 1e-9)
U = ["0 deg"] * 3 + [f"{180 * (k + 1) / m:.10g} deg" for k in range(m)]
U = U + ["180 deg"] * (12 - len(U))
posed("u-bend", 12, U)
posed("end-stop", 8, [f"{k + 1}*th_s" for k in range(8)])
