import sys;sys.path.insert(0,'work');W=sys.argv[1];Q=len(sys.argv)>2;sys.argv=['x']
exec(open('work/render.py').read().split("if __name__=='__main__':\n    a=sys.argv")[0])
setup(50);cl.hide_render=True;c.data.dof.use_dof=True
def aim(p,t,l,fs,foc=None):
    c.location=p;c.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.data.lens=l;c.data.dof.aperture_fstop=fs;c.data.dof.focus_distance=(Vector(foc or t)-Vector(p)).length
def out(n,w,h,s):
    if Q: w//=3;h//=3;s=8
    sc.render.resolution_x=w;sc.render.resolution_y=h;cy.samples=s;sc.render.filepath=f'{R}/work/st/{n}{"_q" if Q else ""}.png';bpy.ops.render.render(write_still=True)
for n in W.split(','):
    if n=='atas':
        aim((-.25,2.2,2.3),(0,.06,.60),58,1.8,(0,.05,.74));key.energy=520;fill.energy=300;rim.energy=420;out(n,1600,1100,40)
    if n=='belakang':
        bl,_=area('bk',(-3.2,4.2,3.4),(0,0,.4),2.4,1.6);bl.color=tuple(WARM);bl.energy=620
        aim((1.5,4.3,1.25),(-.05,.05,.38),80,1.6);key.energy=250;out(n,1600,1100,40);bl.energy=0
    if n=='tepi':
        key.energy=880;fill.energy=620;rim.energy=720;aim((2.1,-2.3,1.15),(.58,-.12,.55),100,1.4);out(n,1200,1400,40)
    if n=='isi':
        for o in bpy.data.objects:
            if o.name in('wall','floor') or o.name.startswith('Cylinder'): o.hide_render=True
        me2=bpy.data.meshes.new('rf');me2.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]);rf=link(bpy.data.objects.new('rf',me2));mm=bpy.data.materials.new('rf');mm.use_nodes=True;bb=mm.node_tree.nodes['Principled BSDF'];bb.inputs['Base Color'].default_value=(.62,.012,.006,1);bb.inputs['Roughness'].default_value=.75;me2.materials.append(mm)
        rot=Matrix.Rotation(-math.pi/2,4,'X')
        body.matrix_world=Matrix.Translation((-1.95,-.38,.19))@rot
        for p in pobj: p[0].location.y=0;p[0].matrix_world=Matrix.Translation((-.38,-.36,-.16))@rot
        strap.matrix_world=Matrix.Translation((1.02,.28,0))@Matrix.Rotation(math.pi/2,4,'Z')
        for l in(fill,rim,wl): l.energy=0
        key.energy=620;key.size=1.2;key.size_y=1.2;_k=[o for o in bpy.data.objects if o.data==key][0];_k.location=(-4.2,4.4,6);_k.rotation_euler=(-_k.location).to_track_quat('-Z','Y').to_euler()
        fill.energy=160;fo=[o for o in bpy.data.objects if o.data==fill][0];fo.location=(3,-3,5);fill.size=4;fill.size_y=4;fill.color=(1,1,1);fo.rotation_euler=(-fo.location).to_track_quat('-Z','Y').to_euler()
        c.data.dof.use_dof=False;aim((0,0,9),(0,.0001,0),52,8);c.rotation_euler=(0,0,0);out(n,2000,900,40)
