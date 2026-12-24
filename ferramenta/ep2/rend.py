import bpy,math,numpy as np
from mathutils import Vector
def col(c):return tuple(float(x) for x in c)+(1.,)
MP=dict(skin=(.48,.25,.0,0,0),shark=(.48,.18,.10,0,0),eye=(.06,0,1,0,0),glow=(.2,0,0,0,0),hair=(.55,0,.05,0,0),tooth=(.18,.1,.6,0,0),wet=(.18,.2,.5,25,.004),gloss=(.22,0,.7,0,0),cloth=(.92,0,0,90,.006),denim=(.88,0,0,130,.008),rubber=(.5,0,.1,0,0),straw=(.8,0,0,40,.01))
class St:
  def __init__(s,w,h,spp,bg=('#ffd9a0','#ff9f6e'),transp=False):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=s.S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03
    S.render.resolution_x,S.render.resolution_y=w,h;S.render.film_transparent=transp;S.view_settings.view_transform='Standard';S.render.use_persistent_data=True;s.m={};s.ob=[]
    wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;b=wd.node_tree.nodes['Background'];b.inputs[0].default_value=(.75,.85,1,1);b.inputs[1].default_value=.42
    for loc,e,c,sz in(((-3.6,-5.0,6.2),400,(1,.93,.84),3.2),((4.6,-4.2,3.0),130,(.80,.88,1),4),((3.0,4.2,5.2),260,(1,.80,.62),2.2),((-3.8,3.6,3.6),170,(.70,.85,1),2.2)):
      bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=e;o.data.color=c;o.data.size=sz;o.rotation_euler=(Vector((0,0,1.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
  def mat(s,n):
    if n in s.m:return s.m[n]
    r,ss_,coat,ns,bd=MP[n];m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='Col';t.links.new(a.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08
    if ss_:b.inputs['Subsurface Weight'].default_value=ss_;b.inputs['Subsurface Radius'].default_value=(1,.35,.2) if n!='shark' else (.4,.7,1);b.inputs['Subsurface Scale'].default_value=.08
    if n in('cloth','denim'):b.inputs['Sheen Weight'].default_value=.35
    if n=='glow':t.links.new(a.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.
    if bd:
      nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=ns;nz.inputs['Detail'].default_value=3;tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],nz.inputs['Vector']);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Distance'].default_value=bd;bp.inputs['Strength'].default_value=.6;t.links.new(nz.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    s.m[n]=m;return m
  def add(s,ms,R=None,t=(0,0,0),k=1.):
    for v,f,c,mn in ms:
      if R is not None:v=v@np.asarray(R).T
      v=v*k+np.array(t);me=bpy.data.meshes.new('x');nv,nf=len(v),len(f);me.vertices.add(nv);me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.loops.add(nf*3);me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel());me.polygons.add(nf);me.polygons.foreach_set('loop_start',np.arange(0,nf*3,3,dtype=np.int32));me.update();me.polygons.foreach_set('use_smooth',np.ones(nf,bool))
      a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');cc=np.ones((nv,4),np.float32);cc[:,:3]=c;a.data.foreach_set('color',cc.ravel());o=bpy.data.objects.new('x',me);s.S.collection.objects.link(o);me.materials.append(s.mat(mn));sm=o.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=3 if mn not in('gloss','glow','tooth') else 1;s.ob.append(o)
  def clear(s):
    for o in s.ob:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
    s.ob=[]
  def cam(s,loc,tg,lens):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.lens=lens;s.S.camera=o
  def floor(s,c='#f7b27a'):
    v=[];f=[];N=24
    prof=[(-12,0),(9,0)]+[(9+3*math.sin(a),3-3*math.cos(a)) for a in np.linspace(0,math.pi/2,12)]+[(12,16)]
    for y,z in prof:v+=[(-30,y,z),(30,y,z)]
    for i in range(len(prof)-1):f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('f');me.from_pydata(v,[],f);o=bpy.data.objects.new('f',me);s.S.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    m=bpy.data.materials.new('f');m.use_nodes=True;h=c.lstrip('#');m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=tuple((int(h[i:i+2],16)/255)**2.2 for i in(0,2,4))+(1,);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9;me.materials.append(m)
  def go(s,p):s.S.render.image_settings.file_format='PNG';s.S.render.filepath=p;bpy.ops.render.render(write_still=True)
