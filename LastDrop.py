import bpy as b, math as m, random
from mathutils import Vector
from pathlib import Path
out=Path(__file__).parent
s=b.data.scenes.new("Last Drop")
b.context.window.scene=s
s.world=b.data.worlds.new("Dusk")
s.world.color=(.09,.14,.23)
s.render.engine='CYCLES'
s.cycles.samples=6
s.cycles.use_denoising=True
s.render.resolution_x=1280
s.render.resolution_y=720
s.render.fps=24
s.frame_end=288
s.render.filepath="//frames/"
def paint(name,c,glow=0):
    a=b.data.materials.new(name)
    a.use_nodes=True
    p=a.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*c,1)
    p.inputs["Emission Color"].default_value=(*c,1)
    p.inputs["Emission Strength"].default_value=glow
    a.diffuse_color=(*c,1)
    return a
gold=paint("Saffron",(.95,.32,.028))
black=paint("Ink",(.012,.023,.04))
steel=paint("Slate",(.09,.16,.21))
blue=paint("Sky",(.04,.8,1),3)
pink=paint("Coral",(1,.065,.14),.4)
green=paint("Mint",(.08,.58,.23))
white=paint("Ivory",(.88,.76,.54))
def part(name,pos,size=None,color=None,parent=None,r=0,ball=False):
    if size is None:b.ops.object.empty_add(radius=.15)
    elif ball:b.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12)
    else:b.ops.mesh.primitive_cube_add()
    o=b.context.object
    o.name=name
    if size:
        o.dimensions=size
        b.ops.object.transform_apply(location=False,rotation=False,scale=True)
        o.data.materials.append(color)
        if ball:b.ops.object.shade_smooth()
        elif r:
            mod=o.modifiers.new("Rounded edges","BEVEL")
            mod.width=r
            mod.segments=4
            o.modifiers.new("Normals","WEIGHTED_NORMAL")
    o.parent=parent
    o.location=pos
    return o
def key(o,f,prop,v):
    setattr(o,prop,v)
    o.keyframe_insert(data_path=prop,frame=f)
def scale(o,f,k):key(o,f,"scale",(k,)*3)
bot=part("01 Robot - drive",(0,0,0))
for f,x in [(1,-2.7),(88,-.8)]:key(bot,f,"location",(x,0,0))
for x in [-.46,.46]:
    part("Track",(x,0,.29),(.44,.97,.58),black,bot,.2)
    part("Hub",(x,-.47,.29),(.26,.05,.26),steel,bot,ball=True)
part("Chassis",(0,0,.94),(1.27,.95,1.03),gold,bot,.2)
part("Battery",(0,-.48,1),(.75,.08,.32),black,bot,.04)
for i in range(3):
    bar=part("Charge",(.2*i-.2,-.53,1),(.14,.04,.18),blue,bot,.015)
    scale(bar,130+i*32,1)
    scale(bar,137+i*32,0)
head=part("02 Head - tilt",(0,0,1.43),parent=bot)
part("Helmet",(0,0,.55),(1.72,1.14,1.12),white,head,.26)
part("Visor",(0,-.51,.55),(1.49,.26,.84),black,head,.125)
for side in [-1,1]:
    part("Ear",(.85*side,0,.56),(.18,.64,.65),gold,head,.08)
    eye=part("Eye",(.31*side,-.65,.55),(.155,.065,.36),blue,head,.032)
    for f,h in [(1,.05),(22,1),(92,1),(96,.08),(100,1),(205,1),(224,.01)]: key(eye,f,"scale",(1,1,h))
for f,t in [(1,0),(75,0),(117,.32),(203,.32),(234,.07)]:
    key(head,f,"rotation_euler",(.28 if f in (1,234) else .08,t,t*.85))
arm=part("03 Watering arm",(.58,0,1.16),parent=bot)
part("Pipe",(.66,0,0),(1.35,.22,.22),steel,arm,.06)
part("Spout",(1.32,0,-.1),(.28,.29,.38),gold,arm,.07)
part("Joint",(0,0,0),(.5,.65,.5),white,arm,ball=True)
for f,t in [(1,0.78),(99,0.78),(143,0),(194,0),(231,0.78)]:key(arm,f,"rotation_euler",(0,t,0))
for start in [150,163,176]:
    d=part("Drop",(1.1,0,.87),(.11,.11,.17),blue,ball=True)
    for f,k in [(start-1,0),(start+3,1),(start+9,1),(start+10,0)]:scale(d,f,k)
    for i in range(11):key(d,start+i,"location",(1.1,0,.87-.008*i*i))
plant=part("04 Flower",(1.1,0,0))
for f,k in [(1,.19),(190,.19),(258,1)]:scale(plant,f,k)
part("Stem",(0,0,.49),(.055,.055,.98),green,plant)
for j in [-1,1]:part("Leaf",(.18*j,0,.39+.095*j),(.52,.12,.17),green,plant,ball=True).rotation_euler.y=-j*.5
bud=part("Bloom",(0,0,.98),parent=plant)
scale(bud,209,0)
scale(bud,265,1)
for i in range(8):
    a=i*m.pi/4
    part("Petal",(.27*m.cos(a),0,.27*m.sin(a)),(.47,.15,.23),pink,bud,ball=True).rotation_euler.y=-a
part("Pollen",(0,-.09,0),(.35,.17,.35),gold,bud,ball=True)
part("Road",(0,0,-.12),(50,50,.24),steel)
random.seed(7)
for i in range(25):
    h=random.uniform(3,10)
    part("Skyline",(random.uniform(-14,14),random.uniform(6,13),h/2),(1.6,2,h),steel,r=.08)
for i in range(75):
    x=random.uniform(-8,8)
    y=random.uniform(1.6,5)
    z=random.uniform(.08,.65)
    part("Rubble",(x,y,z*.32),(z*1.7,z,z),steel,r=.04).rotation_euler=(.2,.3,x)
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,c,w in [((-4,-4,6),(1,.68,.4),950),((2,3,5),(.32,.68,1),1450)]:
    b.ops.object.light_add(type="AREA",location=pos)
    light=b.context.object
    light.data.energy=w
    light.data.color=c
    light.data.shape='DISK'
    light.data.size=4
    aim(light,(0,0,1))
b.ops.object.camera_add()
cam=s.camera=b.context.object
for f,x,y,target in [(1,1,-10,-1),(105,2,-8.2,0),(208,2,-8.2,0),(288,2,-9,0)]:
    key(cam,f,"location",(x,y,2.7))
    aim(cam,(target,0,1.18))
    cam.keyframe_insert(data_path="rotation_euler",frame=f)
for f,label in [(1,"Wake"),(88,"Notice"),(150,"Water"),(205,"Sleep"),(265,"Bloom")]:s.timeline_markers.new(label,frame=f)
for a in b.context.screen.areas:
    if a.type=="VIEW_3D":
        v=a.spaces.active
        v.region_3d.view_perspective='CAMERA'
        v.overlay.show_overlays=False
        v.shading.color_type='MATERIAL'
s.frame_set(154)
b.ops.object.select_all(action='DESELECT')
bot.select_set(True)
b.context.view_layer.objects.active=bot
if b.app.background:
    b.context.preferences.filepaths.save_version=0
    b.ops.wm.save_as_mainfile(filepath=str(out/"LastDrop.blend"))
    s.render.resolution_percentage=50
    for f in (154,275):
        s.frame_set(f)
        s.render.filepath=str(out/("shot%d.png"%f))
        b.ops.render.render(write_still=True)

