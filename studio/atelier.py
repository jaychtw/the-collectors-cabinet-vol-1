"""Lighting and finish study on a separate copy of the display scene."""
import bpy as b
from pathlib import Path
from mathutils import Vector
root=Path(b.data.filepath).parent
s=b.context.scene
s.cycles.samples=18
s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=95
s.render.engine='CYCLES'
s.world.color=(.11,.12,.14)
def render(stem):
 s.render.filepath=str(root/(stem+'.jpg'))
 b.ops.render.render(write_still=True)
render('Before')
for o in list(s.objects):
 if o.type=='LIGHT':o.hide_render=True
def panel(name,pos,look,w,h,p,color):
 light=b.data.lights.new(name,'AREA')
 light.shape='RECTANGLE';light.size=w;light.size_y=h;light.energy=p;light.color=color
 o=b.data.objects.new(name,light);s.collection.objects.link(o);o.location=pos
 o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler()
panel('Warm silk',(-4,4,6),(-2,1,0),3.7,5.5,475,(1,.87,.71))
panel('Cool strip',(4,-2,4),(2,0,0),1.15,8,360,(.66,.78,1))
panel('Ribbon',(-2,-5,2),(0,1,0),7,.55,210,(1,.84,.64))
panel('Overhead',(1,5,8),(1,0,0),1.7,7,245,(1,.98,.95))
for mat in b.data.materials:
 if not mat.use_nodes:continue
 nodes=mat.node_tree.nodes;link=mat.node_tree.links.new;sh=nodes.get('Principled BSDF')
 if not sh: continue
 def new(typ,x,y):
  a=nodes.new('ShaderNode'+typ);a.location=(x,y);return a
 tex=new('TexCoord',-1160,-520)
 stretch=new('VectorMath',-920,-520);stretch.operation='MULTIPLY'
 stretch.inputs[1].default_value={'Grain':(1.6,16,3),'Velvet':(1,1,1),'Twill':(1,1,1)}.get(mat.name,(1,14,4))
 link(tex.outputs['Object'],stretch.inputs[0])
 n=new('TexNoise',-690,-520);n.inputs['Scale'].default_value={'Velvet':120,'Grain':1.9}.get(mat.name,42)
 n.inputs['Detail'].default_value=4;link(stretch.outputs[0],n.inputs[0])
 bump=new('Bump',-210,-480);bump.inputs['Strength'].default_value=.32 if mat.name=='Velvet' else .11
 bump.inputs['Distance'].default_value=.006 if mat.name=='Velvet' else .00085
 link(n.outputs[0],bump.inputs['Height']);link(bump.outputs[0],sh.inputs['Normal'])
 if mat.name in ('Grain','Velvet','Cloud'):
  ramp=new('ValToRGB',-436,-790)
  low,hi={'Grain':((.026,.006,.003,1),(.41,.13,.026,1)),'Velvet':((.004,.005,.007,1),(.035,.026,.023,1)),'Cloud':((.09,.25,.26,1),(.83,.92,.77,1))}[mat.name]
  for e,p,c in zip(ramp.color_ramp.elements,(.24,.76),(low,hi)):e.color=c;e.position=p
  link(n.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],sh.inputs['Base Color'])
  sh.inputs['Coat Weight'].default_value=0 if mat.name=='Velvet' else .19
 if mat.name in ('Violet','Enamel','Midnight'):sh.inputs['Coat Weight'].default_value=.28
 if mat.name in ('Satin','Smoke','Slate','Honey'):sh.inputs['Anisotropic'].default_value=.34
s.render.filepath='//Atelier.jpg'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Cabinet_Atelier.blend'),compress=True)
render('Atelier')
