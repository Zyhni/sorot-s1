import sys;sys.path.insert(0,'work');sys.argv=['x']
exec(open('work/render.py').read().split("if __name__=='__main__':\n    a=sys.argv")[0])
os.makedirs('work/tajam',exist_ok=True);sc.render.resolution_x=1920;sc.render.resolution_y=1080;cy.samples=28
for f in(0,46,74,105,131):
    setup(f);sc.render.filepath=f'{R}/work/tajam/{f:03d}.png';bpy.ops.render.render(write_still=True)
