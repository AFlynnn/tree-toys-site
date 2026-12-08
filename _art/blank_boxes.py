import bpy, math, json, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
W,H,S = int(sys.argv[-3]), int(sys.argv[-2]), int(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.film_transparent=True
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.color_depth='16'
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
world=bpy.data.worlds.new('w'); sc.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); world.node_tree.nodes['Background'].inputs[1].default_value=0.10
def mat(name,col,rough):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; return m
card=mat('card',(0.93,0.93,0.92),0.5)
# name, width, depth, height, x, y, yaw(deg)
BOX=[('tall',0.250,0.085,0.330,-0.345,0.050,24),('wide',0.360,0.095,0.245,0.020,-0.060,17),('square',0.265,0.080,0.265,0.395,0.060,27)]
objs={}
for n,w,d,h,x,y,yaw in BOX:
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,h/2)); o=bpy.context.object; o.name=n
    o.scale=(w,d,h); o.rotation_euler=(0,0,math.radians(yaw)); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    bv=o.modifiers.new('bv','BEVEL'); bv.width=0.0022; bv.segments=3
    o.data.materials.append(card); objs[n]=(o,w,d,h)
    for p in o.data.polygons: p.use_smooth=False
bpy.ops.mesh.primitive_plane_add(size=20,location=(0,0,0)); g=bpy.context.object; g.is_shadow_catcher=True
def area(name,loc,size,energy,target=(0,0,0.14)):
    l=bpy.data.lights.new(name,'AREA'); l.size=size; l.energy=energy; o=bpy.data.objects.new(name,l); sc.collection.objects.link(o); o.location=loc
    d=Vector(target)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); return o
area('key',(-0.9,-2.5,1.9),1.3,58)      # front right high: front faces bright
area('top',(0.5,0.3,2.0),1.0,34)      # top softbox
area('fill',(2.2,-1.4,0.6),1.6,7)     # left fill keeps the side panels readable
cam=bpy.data.cameras.new('c'); cam.lens=96; cam.sensor_width=36; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
co.location=(-0.55,-3.3,0.66); tgt=Vector((0.02,0,0.150)); co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler()
bpy.context.view_layer.update()
def proj(o,p):
    v=world_to_camera_view(sc,co,o.matrix_world@Vector(p)); return [round(v.x,5),round(1-v.y,5)]
out={}
for n,(o,w,d,h) in objs.items():
    x,y,z=w/2,d/2,h/2
    out[n]={'front':[proj(o,(-x,-y,z)),proj(o,(x,-y,z)),proj(o,(x,-y,-z)),proj(o,(-x,-y,-z))],
            'side':[proj(o,(-x,y,z)),proj(o,(-x,-y,z)),proj(o,(-x,-y,-z)),proj(o,(-x,y,-z))],
            'top':[proj(o,(-x,y,z)),proj(o,(x,y,z)),proj(o,(x,-y,z)),proj(o,(-x,-y,z))],
            'aspect':{'front':w/h,'side':d/h,'top':w/d}}
json.dump(out,open('_art/out/quads.json','w'),indent=1)
sc.render.filepath='_art/out/blank.png'
bpy.ops.render.render(write_still=True)
