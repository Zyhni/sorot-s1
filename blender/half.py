import sys;sys.path.insert(0,'work');sys.argv=['x']
exec(open('work/render.py').read().split("if __name__=='__main__':\n    a=sys.argv")[0])
os.makedirs('work/half',exist_ok=True);sc.render.resolution_x=1280;sc.render.resolution_y=720;cy.samples=9
O=list(range(86,126))+list(range(12,34))+list(range(34,86))+list(range(0,12))+list(range(126,131))
for i in O:
    p=f'{R}/work/half/{i:03d}.png'
    if os.path.exists(p): continue
    setup(i+.5);sc.render.filepath=p;bpy.ops.render.render(write_still=True)
