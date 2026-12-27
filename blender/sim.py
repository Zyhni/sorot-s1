import sys;sys.path.insert(0,'work')
from scene import *
# colliders
fl=bpy.data.meshes.new('fl');fl.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]);fl=link(bpy.data.objects.new('fl',fl))
cols=[body,fl]+[p[0] for p in pobj if p[4] or p[0].name in('L11','L4')]
for o in cols:
    o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.025;o.collision.cloth_friction=8
N=120;W=3.7
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=N,y_segments=N,size=W/2)
m=bpy.data.meshes.new('cl');bm.to_mesh(m);bm.free();cl=link(bpy.data.objects.new('Cloth',m))
m.transform(Matrix.Translation((0,-.25,1.15))@Matrix.Rotation(.3,4,'Z'))
# pinned grip: a small fold on the far-right edge, moved by a shape key driver
pts=np.array([v.co[:] for v in m.vertices]);g=np.array([1.75,1.2,1.15]);d=np.linalg.norm(pts-g,axis=1);
idx=np.where(d<d.min()+.22)[0]
vg=cl.vertex_groups.new(name='pin');vg.add([int(i) for i in idx],1,'REPLACE')
h=link(bpy.data.objects.new('H',None));gp=Vector(pts[idx].mean(0));h.location=gp;bpy.context.view_layer.update()
hk=cl.modifiers.new('hk','HOOK');hk.object=h;hk.vertex_group='pin';hk.matrix_inverse=h.matrix_world.inverted()
def key(f,p): h.location=p;h.keyframe_insert('location',frame=f)
key(1,gp);key(28,(1.55,1.0,.06));key(48,(1.55,1.0,.06));key(66,(1.7,1.3,1.9));key(84,(2.6,1.9,2.6));key(104,(6.5,3.2,2.9));key(120,(10.5,4,2.6))
c=cl.modifiers.new('cloth','CLOTH');s=c.settings;s.quality=8;s.mass=.12;s.tension_stiffness=18;s.compression_stiffness=18;s.shear_stiffness=8;s.bending_stiffness=.06;s.air_damping=1.2;s.vertex_group_mass='pin'
c.collision_settings.collision_quality=3;c.collision_settings.distance_min=.012;c.collision_settings.use_self_collision=True;c.collision_settings.self_distance_min=.01
c.point_cache.frame_start=1;c.point_cache.frame_end=120
sc.frame_end=120;out=[]
for f in range(1,121):
    sc.frame_set(f);e=cl.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    a=np.empty(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',a);out.append(a.reshape(-1,3))
np.savez_compressed('work/cloth.npz',v=np.array(out),f=np.array([p.vertices[:] for p in m.polygons]))
for f in(47,60,75,90,105,119): print('SIM',f,out[f].min(0),out[f].max(0))
