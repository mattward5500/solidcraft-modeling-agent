"""Writes build.json for twist-coupon (shape study 8). build(mid=False) gives the two-section version compared in the README."""
import json, os
def cmd(c, **p): return {"command": c, "params": p}
PARAMS = [("coupon_l", "68 mm", "Length from the base section to the end section, along Z. Range 50 to 90 mm.", None),
          ("base_w", "48 mm", "Base rounded rectangle width along X. Range 36 to 60 mm.", None),
          ("base_d", "18 mm", "Base rounded rectangle depth along Y. Range 12 to 24 mm.", None),
          ("base_r", "4 mm", "Base corner radius. Range 2 to 6 mm, under base_d/2.", None),
          ("end_w", "36 mm", "End rounded rectangle width, before the twist. Range 24 to 48 mm.", None),
          ("end_d", "12 mm", "End rounded rectangle depth, before the twist. Range 8 to 18 mm.", None),
          ("end_r", "3 mm", "End corner radius. Range 1.5 to 5 mm, under end_d/2.", None),
          ("cap_twist", "10 deg", "Clocking of the end section about the length axis, counterclockwise seen from the end. Range 0 to 30 deg.", "deg")]
def rrect(w, d, r, ang=None):
    """lines and corner arcs of a rounded rectangle w x d, corner radius r, centred on the origin and turned by ang
    (an angle parameter) about it; every point an expression. Order: bottom, BR, right, TR, top, TL, left, BL."""
    def P(x, y):
        if ang is None: return [f"({x}) + {w} * 0", f"({y}) + {d} * 0"]
        return [f"({x}) * cos({ang}) - ({y}) * sin({ang})", f"({x}) * sin({ang}) + ({y}) * cos({ang})"]
    hx, hy, k = f"{w} / 2", f"{d} / 2", f"{r} * (1 - 0.70710678118654752)"
    c = []
    # straight sides
    c.append(cmd("sketch.line", points=[P(f"-{hx} + {r}", f"-{hy}"), P(f"{hx} - {r}", f"-{hy}")]))
    c.append(cmd("sketch.arc.three_point", start=P(f"{hx} - {r}", f"-{hy}"), end=P(f"{hx}", f"-{hy} + {r}"), through=P(f"{hx} - {k}", f"-{hy} + {k}")))
    c.append(cmd("sketch.line", points=[P(f"{hx}", f"-{hy} + {r}"), P(f"{hx}", f"{hy} - {r}")]))
    c.append(cmd("sketch.arc.three_point", start=P(f"{hx}", f"{hy} - {r}"), end=P(f"{hx} - {r}", f"{hy}"), through=P(f"{hx} - {k}", f"{hy} - {k}")))
    c.append(cmd("sketch.line", points=[P(f"{hx} - {r}", f"{hy}"), P(f"-{hx} + {r}", f"{hy}")]))
    c.append(cmd("sketch.arc.three_point", start=P(f"-{hx} + {r}", f"{hy}"), end=P(f"-{hx}", f"{hy} - {r}"), through=P(f"-{hx} + {k}", f"{hy} - {k}")))
    c.append(cmd("sketch.line", points=[P(f"-{hx}", f"{hy} - {r}"), P(f"-{hx}", f"-{hy} + {r}")]))
    c.append(cmd("sketch.arc.three_point", start=P(f"-{hx}", f"-{hy} + {r}"), end=P(f"-{hx} + {r}", f"-{hy}"), through=P(f"-{hx} + {k}", f"-{hy} + {k}")))
    return c
def build(mid=True):
    c = []
    for n, e, k, u in PARAMS:
        p = dict(name=n, expression=e, comment=k, favorite=True)
        if u: p["unit"] = u
        c.append(cmd("parameters.add", **p))
    c += [cmd("sketch.create", plane="XY", name="Base Section")] + rrect("base_w", "base_d", "base_r") + [cmd("sketch.finish")]
    secs = [{"sketch": "Base Section"}]
    if mid:
        c += [cmd("sketch.create", plane="XY", name="Mid Section", offset="coupon_l / 2")] + \
             rrect("(base_w + end_w) / 2", "(base_d + end_d) / 2", "(base_r + end_r) / 2", "cap_twist / 2") + [cmd("sketch.finish")]
        secs.append({"sketch": "Mid Section"})
    c += [cmd("sketch.create", plane="XY", name="End Section", offset="coupon_l")] + rrect("end_w", "end_d", "end_r", "cap_twist") + [cmd("sketch.finish")]
    secs.append({"sketch": "End Section"})
    c += [cmd("solid.loft", sections=secs, name="Coupon Loft", body_name="Coupon"),
          cmd("body.print_face", body="Coupon", point=[0, 0, 0])]
    return {"commands": c}
if __name__ == "__main__":
    json.dump(build(), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build.json"), "w"), indent=1)
