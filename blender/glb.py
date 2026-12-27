import sys;sys.path.insert(0,'work')
from scene import *
# web model: lens parts stay separate so the page can explode them; small textures
for im in bpy.data.images:
    if im.size[0]>1024: im.scale(1024,1024)
g=bpy.data.materials['Camera_01_lens'];b=[n for n in g.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
for i in list(b.inputs):
    for l in list(i.links): g.node_tree.links.remove(l)
b.inputs['Base Color'].default_value=(.10,.09,.2,1);b.inputs['Roughness'].default_value=.03;b.inputs['Metallic'].default_value=.0;b.inputs['Alpha'].default_value=.55
g.name='glass'
gap=.062;cur=-.36
for q in[q for q in pobj if q[0].name=='L1']: bpy.data.objects.remove(q[0]);pobj.remove(q)
for o,y,wd,dp,mm in pobj: cur-=dp/2+gap;o['dy']=cur-y;cur-=dp/2
bpy.ops.export_scene.gltf(filepath=R+'/work/s1.glb',export_format='GLB',export_image_format='JPEG',export_image_quality=82,export_extras=True)
