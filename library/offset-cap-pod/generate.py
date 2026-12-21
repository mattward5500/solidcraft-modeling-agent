"""Writes build.json for offset-cap-pod (shape study 7)."""
import json, os
def cmd(c, **p): return {"command": c, "params": p}
def build():
    P = [("base_l", "80 mm", "Base ellipse length along X. Range 60 to 100 mm."),
         ("base_w", "52 mm", "Base ellipse width along Y, the short axis. Range 40 to 64 mm."),
         ("top_l", "48 mm", "Cap ellipse length along X. Range 30 to 60 mm."),
         ("top_w", "28 mm", "Cap ellipse width along Y. Range 16 to 36 mm."),
         ("pod_h", "24 mm", "Height from the flat base to the flat cap. Range 16 to 32 mm."),
         ("cap_offset_y", "4 mm", "Shift of the cap ellipse along +Y, the short axis, without turning it. Range 0 to 10 mm. Keep it at least 2 mm under (base_w - top_w)/2 so the +Y flank still leans in."),
         ("fullness", "0.8", "Flank fullness: 0 gives straight flanks, 1 an upright foot that rolls over into the cap. Range 0 to 1.")]
    c = []
    for n, e, k in P:
        p = dict(name=n, expression=e, comment=k, favorite=True)
        if n == "fullness": p["unit"] = "none"
        c.append(cmd("parameters.add", **p))
    c.append(cmd("parameters.add", name="mid_t", expression="0.5 - 0.25 * fullness", unit="none", favorite=False,
                 comment="Derived: how far the mid-height section has moved from the base section toward the cap section (0.25 to 0.5)."))
    c += [cmd("sketch.create", plane="XY", name="Base Section"),
          cmd("sketch.ellipse", center=["base_l * 0", "base_w * 0"], major=["base_l / 2", "base_w * 0"], minor_radius="base_w / 2", axes=False),
          cmd("sketch.finish"),
          cmd("sketch.create", plane="XY", name="Mid Section", offset="pod_h / 2"),
          cmd("sketch.ellipse", center=["base_l * 0", "cap_offset_y * mid_t"],
              major=["base_l / 2 + (top_l / 2 - base_l / 2) * mid_t", "cap_offset_y * mid_t"],
              minor_radius="base_w / 2 + (top_w / 2 - base_w / 2) * mid_t", axes=False),
          cmd("sketch.finish"),
          cmd("sketch.create", plane="XY", name="Cap Section", offset="pod_h"),
          cmd("sketch.ellipse", center=["base_l * 0", "cap_offset_y"], major=["top_l / 2", "cap_offset_y"], minor_radius="top_w / 2", axes=False),
          cmd("sketch.finish"),
          cmd("solid.loft", sections=[{"sketch": "Base Section"}, {"sketch": "Mid Section"}, {"sketch": "Cap Section"}], name="Pod Loft", body_name="Pod"),
          cmd("body.print_face", body="Pod", point=[0, 0, 0])]
    return {"commands": c}
if __name__ == "__main__":
    json.dump(build(), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build.json"), "w"), indent=1)
