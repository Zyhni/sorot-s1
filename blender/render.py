import sys;sys.path.insert(0,'work')
from scene import *
NF=132
def ss(a,b,x): t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
def tex(nt,p,cs=None,x=None,vec=None):
    n=nt.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(R+'/assets/tex/'+p,check_existing=True)
    if cs:n.image.colorspace_settings.name=cs
    nt.links.new(vec,n.inputs[0]);return n
def plane(name,verts,t,rep,rough,dark):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=(c[0]*rep,c[1]*rep)
    o=link(bpy.data.objects.new(name,me));m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    u=nt.nodes.new('ShaderNodeUVMap').outputs[0]
    a=tex(nt,t+'_Diffuse.jpg',None,vec=u);mx=nt.nodes.new('ShaderNodeBrightContrast');g=nt.nodes.new('ShaderNodeHueSaturation');g.inputs['Value'].default_value=dark;g.inputs['Saturation'].default_value=.3
    nt.links.new(a.outputs[0],g.inputs['Color']);nt.links.new(g.outputs[0],b.inputs['Base Color'])
    r=tex(nt,t+'_Rough.jpg','Non-Color',vec=u);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=rough[0];mr.inputs[4].default_value=rough[1];nt.links.new(r.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[0],b.inputs['Roughness'])
    nn=tex(nt,t+'_nor_gl.jpg','Non-Color',vec=u);nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=.6;nt.links.new(nn.outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],b.inputs['Normal'])
    me.materials.append(m);return o
plane('floor',[(-14,-14,0),(14,-14,0),(14,14,0),(-14,14,0)],'concrete_floor_worn_001',5,(.12,.6),.35)
plane('wall',[(-14,6.5,0),(14,6.5,0),(14,6.5,28),(-14,6.5,28)],'concrete_wall_008',4,(.5,.9),.8)
# real glass
gm=bpy.data.materials['Camera_01_lens'];gm.use_nodes=True;nt=gm.node_tree;nt.nodes.clear()
b=nt.nodes.new('ShaderNodeBsdfPrincipled');b.inputs['Base Color'].default_value=(.97,.98,1,1);b.inputs['Roughness'].default_value=.01;b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.52
b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Tint'].default_value=(.8,.75,1,1);b.inputs['Coat Roughness'].default_value=.01
nt.links.new(b.outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs[0])
# cloth
d=np.load('work/cloth.npz');CV,CF=d['v'],d['f']
cm=bpy.data.meshes.new('cloth');cm.from_pydata(CV[47].tolist(),[],CF.tolist());cl=link(bpy.data.objects.new('cloth',cm));cm.shade_smooth()
sb=cl.modifiers.new('s','SUBSURF');sb.render_levels=2;sb.levels=0;so=cl.modifiers.new('so','SOLIDIFY');so.thickness=.008
m=bpy.data.materials.new('cloth');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.78,.76,.73,1);b.inputs['Roughness'].default_value=.55;b.inputs['Sheen Weight'].default_value=.5;cm.materials.append(m)
# lights
def area(n,p,t,sx,sy):
    l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;o=link(bpy.data.objects.new(n,l));o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();return l,o
key,_=area('key',(-3.6,-2.6,4.2),(0,-.3,.3),2.6,1.6)
fill,_=area('fill',(4.8,-3.5,2.4),(0,-.5,.3),.5,3)
rim,_=area('rim',(1.5,3.6,2.6),(0,0,.5),4,.5)
wl,_=area('wall',(0,4.2,.5),(0,6.5,2.0),6,.4)
def tube(p,q,r=.028):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,location=(p+q)/2,rotation=(q-p).to_track_quat('Z','Y').to_euler());return bpy.context.object
tm=bpy.data.materials.new('tube');tm.use_nodes=True;tn=tm.node_tree;tn.nodes.clear();em=tn.nodes.new('ShaderNodeEmission');tn.links.new(em.outputs[0],tn.nodes.new('ShaderNodeOutputMaterial').inputs[0])
for a,c in(((-3.4,5.6,3.3),(3.4,5.6,3.3)),): tube(a,c,.04).data.materials.append(tm)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.004,.004,.005,1)
c=link(bpy.data.objects.new('cam',bpy.data.cameras.new('cam')));sc.camera=c;c.data.dof.use_dof=True;c.data.sensor_width=36
#       frame  position            target            lens fstop
KEYS=[(0,(.9,-6.6,1.35),(0,0,.92),50,.9),(22,(2.4,-5.6,1.2),(.05,0,.72),50,.9),(44,(-1.6,-4.6,1.25),(.0,0,.52),50,.7),(60,(-2.6,-2.9,1.0),(.05,-.2,.42),52,.5),(74,(-.55,-2.85,.62),(.1,-.45,.36),66,1.3),(88,(3.4,-4.0,1.1),(.05,-.7,.42),50,.8),(102,(5.5,-4.0,1.5),(.05,-1.22,.44),44,2.2),(112,(5.0,-4.7,1.25),(.05,-1.2,.44),44,2.2),(124,(1.6,-5.4,.75),(0,-.1,.6),50,.8),(131,(.35,-5.7,.6),(0,0,.66),50,.8)]
def interp(f):
    ks=KEYS;i=max(0,min(len(ks)-2,max([j for j,k in enumerate(ks) if k[0]<=f]+[0])))
    v=[np.array([*k[1],*k[2],k[3],k[4]]) for k in ks];t0,t1=ks[i][0],ks[i+1][0];u=(f-t0)/(t1-t0)
    def tan(j):
        if j in(0,len(ks)-1): return np.zeros(8)
        return (v[j+1]-v[j-1])/(ks[j+1][0]-ks[j-1][0])
    h=t1-t0;return (2*u**3-3*u*u+1)*v[i]+(u**3-2*u*u+u)*h*tan(i)+(3*u*u-2*u**3)*v[i+1]+(u**3-u*u)*h*tan(i+1)
RED=np.array([1,.035,.02]);WARM=np.array([1,.80,.60]);COOL=np.array([.82,.9,1])
gap=.062;cur=-.36;TY=[]
for q in[q for q in pobj if q[0].name=='L1']: q[0].hide_render=True;pobj.remove(q)
for o,y,wd,dp,mm in pobj: cur-=dp/2+gap;TY.append(cur-y);cur-=dp/2
def setup(f):
    a=interp(f);a[3]+=ss(28,44,f)*(.32-.04*ss(56,72,f))*(1-ss(78,88,f));c.location=a[:3];c.rotation_euler=(Vector(a[3:6])-Vector(a[:3])).to_track_quat('-Z','Y').to_euler();c.data.lens=a[6];c.data.dof.aperture_fstop=a[7]
    # cloth: hidden settle ends at 47, unveiled across frames 6..46
    s=47+max(0,(f-5)/40)*72;cl.hide_render=s>=118.9
    if s<119:
        i=int(s);u=s-i;cm.vertices.foreach_set('co',(CV[i]*(1-u)+CV[min(119,i+1)]*u).ravel());cm.update()
    e=ss(84,102,f)*(1-ss(111,126,f))
    for k,(p,t) in enumerate(zip(pobj,TY)): p[0].location.y=t*e
    x=(p[3] if 0 else 0)
    lit=ss(20,46,f);end=ss(113,131,f)
    def col(l,cc,e): l.color=tuple(cc);l.energy=e
    col(key,RED*(1-lit)+WARM*lit,(260*(1-lit)+880*lit)*(1-.62*end))
    col(fill,RED*(1-lit)+COOL*lit,(70*(1-lit)+620*lit)*(1-.7*end))
    col(rim,RED*(1-lit)+COOL*lit,240*(1-lit)+720*lit)
    r2=lit*(1-ss(110,122,f));col(wl,RED*(1-r2)+WARM*r2,110*(1-lit)+45*lit+200*end)
    tc=RED*(1-r2)+np.array([1,.93,.85])*r2;em.inputs[0].default_value=(*tc,1);em.inputs[1].default_value=9+5*lit
    c.data.dof.focus_distance=(Vector((.1,-.45-.2*ss(60,74,f)*(1-ss(80,90,f))-.85*e,.4))-c.location).length
sc.render.engine='CYCLES';cy=sc.cycles;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=7;cy.transmission_bounces=7;cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=4;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05
sc.render.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.image_settings.file_format='PNG'
def go(frames,w,h,smp,out):
    os.makedirs(out,exist_ok=True);sc.render.resolution_x=w;sc.render.resolution_y=h;cy.samples=smp
    for f in frames:
        p=f'{R}/{out}/{f:03d}.png'
        if os.path.exists(p): continue
        setup(f);sc.render.filepath=p;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=sys.argv;go(eval(a[1]),int(a[2]),int(a[3]),int(a[4]),a[5])
