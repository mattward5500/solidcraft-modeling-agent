
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]/"library"
ENC=dict(case_l=84,case_w=54,wall=3,base_t=3,rim_h=18,cover=3,rail_depth=2,rail_w=2,fit_gap=0.3,boss_r=5,rim_screw_x=36,rim_screw_y=18,lid_clear=3.4,pilot=2.5,board_x=23,board_y=10,board_pad_r=3.5,board_rise=5,board_pilot=2.2,notch_w=12,notch_depth=9)
PLATE=dict(plate_l=90,plate_w=36,thickness=3,mount_x=33,mount_y=11,hole_d=3.4,port_w=15,port_h=9,port_x=8,port_y=2)
class Model:
 def __init__(self,p):
  self.commands=[]
  for k,v in p.items(): self.add("parameters.add",name=k,expression=f"{v} mm")
 def add(self,cmd,**kw): self.commands.append(dict(command=cmd,params=kw))
 def sketch(self,name,offset=None,plane="XY"):
  self.add("sketch.create",name=name,plane=plane,**({"offset":offset} if offset is not None else {}))
  self.current=name
 def rect(self,x0,y0,x1,y1):
  self.add("sketch.rectangle.two_point",p0=[x0,y0],p1=[x1,y1])
 def box(self,l,w,inset=""):
  self.rect(f"-{l}/2{inset}", f"-{w}/2{inset}",f"{l}/2{inset.replace('+','-')}", f"{w}/2{inset.replace('+','-')}")
 def circ(self,x,y,r=None,d=None):
  self.add("sketch.circle.center",center=[x,y],**({"radius":r} if r else {"diameter":d}))
 def four(self,x,y,**kw):
  for a in ("-","+"):
   for b in ("-","+"):
    self.circ(a+x if a=="-" else x,b+y if b=="-" else y,**kw)
 def ex(self,name,dist,op="new",**kw):
  self.add("sketch.finish")
  self.add("solid.extrude",name=name,sketch=self.current,distance=dist,operation=op,**kw)
 def write(self,slug):
  path=ROOT/slug
  path.mkdir(parents=True,exist_ok=True)
  (path/"build.json").write_text(json.dumps({"commands":self.commands},indent=2)+"\n")
def port_plate():
 m=Model(PLATE)
 m.sketch("Plate outline")
 m.box("plate_l","plate_w")
 m.ex("Plate stock","thickness",body_name="Rear I/O plate")
 m.sketch("Fixed interface locations")
 m.four("mount_x","mount_y",d="hole_d")
 m.rect("port_x-port_w/2","port_y-port_h/2","port_x+port_w/2","port_y+port_h/2")
 m.ex("Through holes and connector window","thickness","cut",targets=["Rear I/O plate"])
 m.write("rear-io-plate")
def tray():
 m=Model(ENC)
 m.sketch("Outer base_t footprint"); m.box("case_l","case_w")
 m.ex("Tray base_t","base_t",body_name="Electronics tray")
 m.sketch("Wall ring at base_t","base_t")
 m.box("case_l","case_w"); m.box("case_l","case_w","+wall")
 m.ex("Perimeter walls","rim_h","join",targets=["Electronics tray"])
 m.sketch("Cover screw towers at base_t","base_t"); m.four("rim_screw_x","rim_screw_y",r="boss_r")
 m.ex("Cover screw towers","rim_h","join",targets=["Electronics tray"])
 m.sketch("Cover pilot pattern","base_t+rim_h")
 m.four("rim_screw_x","rim_screw_y",d="pilot")
 m.ex("Cover screw pilot holes","rim_h-2 mm","cut",direction="negative",targets=["Electronics tray"])
 m.sketch("Board mounting pattern","base_t"); m.four("board_x","board_y",r="board_pad_r")
 m.ex("Board standoffs","board_rise","join",targets=["Electronics tray"])
 m.sketch("Board pilot pattern","base_t+board_rise"); m.four("board_x","board_y",d="board_pilot")
 m.ex("Board screw pilot holes","board_rise-1 mm","cut",direction="negative",targets=["Electronics tray"])
 m.sketch("Open-top cable exit","base_t+rim_h")
 m.rect("-notch_w/2","case_w/2-wall-1 mm","notch_w/2","case_w/2+1 mm")
 m.ex("Cable exit notch","notch_depth","cut",direction="negative",targets=["Electronics tray"])
 m.write("electronics-tray")
def lid():
 m=Model(ENC)
 m.sketch("Lid outer footprint","rail_depth"); m.box("case_l","case_w")
 m.ex("Lid deck","cover",body_name="Electronics lid")
 m.sketch("Interrupted locating rails","rail_depth")
 for y in (-1,1):
  e="case_w/2-wall-fit_gap"
  y0,y1=(f"-({e})",f"-({e})+rail_w") if y<0 else (e+"-rail_w",e)
  # Leave the center notch free, and keep away from the corner bosses.
  for x0,x1 in [("-case_l/4","-notch_w/2-2 mm"),("notch_w/2+2 mm","case_l/4")]:
   m.rect(x0,y0,x1,y1)
 m.ex("Underside locating rails","rail_depth","join",direction="negative",targets=["Electronics lid"])
 m.sketch("Cover mounting pattern","rail_depth"); m.four("rim_screw_x","rim_screw_y",d="lid_clear")
 m.ex("Lid screw clearances","cover","cut",targets=["Electronics lid"])
 m.write("electronics-lid")
if __name__=="__main__":
 port_plate()
 tray()
 lid()
