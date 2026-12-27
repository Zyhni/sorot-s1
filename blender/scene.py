import bpy,bmesh,os,sys,math,numpy as np
from mathutils import Vector,Matrix
R=os.path.abspath('.');S=10
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def link(o): sc.collection.objects.link(o);return o
bpy.ops.import_scene.gltf(filepath=R+'/assets/cam/cam.gltf')
cam0=bpy.data.objects['Camera_01'];strap=bpy.data.objects['Camera_01_strap']
for o in(cam0,strap):
    o.data.transform(Matrix.Scale(S,4)@o.matrix_world);o.matrix_world=Matrix()
# split lens parts for the exploded view
def split():
    bm=bmesh.new();bm.from_mesh(cam0.data);bm.verts.ensure_lookup_table()
    pos={}
    for v in bm.verts: pos.setdefault(tuple(round(c,5) for c in v.co),[]).append(v)
    seen=set();parts=[]
    for v in bm.verts:
        if v in seen: continue
        st=[v];seen.add(v);c=[]
        while st:
            a=st.pop();c.append(a)
            for w in [e.other_vert(a) for e in a.link_edges]+pos[tuple(round(x,5) for x in a.co)]:
                if w not in seen: seen.add(w);st.append(w)
        parts.append([x.index for x in c])
    bm.free();return parts
parts=split();me=cam0.data;co=np.array([v.co[:] for v in me.vertices]);lens=[]
for p in parts:
    a,b=co[p].min(0),co[p].max(0);c=(a+b)/2
    if b[1]<-.10 and abs(c[0]-.1)<.02 and abs(c[2]-.34)<.02 and b[0]-a[0]>.2: lens.append((c[1],p,b[0]-a[0],b[1]-a[1]))
# tiny bits attached to the lens (e.g. mount lever, index dot)
main=max(lens,key=lambda t:len(t[1]))
allens={i for l in lens for i in l[1]}
for p in parts:
    a,b=co[p].min(0),co[p].max(0);c=(a+b)/2
    if p[0] not in allens and a[1]<-.215 and -.2<c[0]<.4: main[1].extend(p)
lens.sort(key=lambda t:-t[0]);pobj=[]
def sub(idx,name):
    keep=set(idx);bm=bmesh.new();o=cam0.copy();o.data=cam0.data.copy();o.name=name;bm.from_mesh(o.data);bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in keep],context='VERTS');bm.to_mesh(o.data);bm.free();return link(o)
used=set()
for i,(y,p,w,d) in enumerate(lens): pobj.append((sub(p,f'L{i}'),y,w,d,p is main[1]));used|=set(p)
body=sub([i for i in range(len(co)) if i not in used],'Body');bpy.data.objects.remove(cam0)
if __name__=='__main__' or True:
    for o,y,w,d,m in pobj: print('PART',o.name,round(y,3),round(w,2),round(d,2),len(o.data.vertices),{o.material_slots[f.material_index].name for f in o.data.polygons},'MAIN' if m else '')
# explode offsets: rear parts spread behind barrel, front ones ahead
n=len(pobj);mi=[k for k,p in enumerate(pobj) if p[4]][0]
OFF=[-(.18+.235*k) for k in range(n)]
