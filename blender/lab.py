import sys,json;sys.path.insert(0,'work');sys.argv=['x']
exec(open('work/render.py').read().split("if __name__")[0])
from bpy_extras.object_utils import world_to_camera_view as wv
sc.render.resolution_x=1280;sc.render.resolution_y=720
ob={p[0].name:p[0] for p in pobj};o={}
for f in range(94,120):
    setup(f);bpy.context.view_layer.update();r=[]
    for n in('L12','L8','L6','L4'):
        q=ob[n];bb=[q.matrix_world@Vector(c) for c in q.bound_box];m=sum(bb,Vector())/8;m.z=max(b.z for b in bb)
        v=wv(sc,c,m);r+=[round(v.x,4),round(1-v.y,4)]
    v=wv(sc,c,Vector((.1,-.2,.60)));r+=[round(v.x,4),round(1-v.y,4)]
    o[f]=r
json.dump(o,open('work/lab.json','w'),separators=(',',':'));print('LAB',o[106])
