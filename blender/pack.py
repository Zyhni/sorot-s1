# pilih sumber terbaik untuk tiap 263 gambar: render asli > interpolasi
import os,glob,subprocess,base64,json,shutil
from concurrent.futures import ThreadPoolExecutor
run=lambda *a:subprocess.run(a,check=True)
have=sorted(int(os.path.basename(p)[:3]) for p in glob.glob('work/seq/*.png'))
shutil.rmtree('work/mix',ignore_errors=True);os.makedirs('work/mix')
MC='mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none'
def interp(ks,step,out):   # ks: frame film berjarak sama; hasil pada indeks 2*k
    d=f'work/mix/{out}';os.makedirs(d+'/i');os.makedirs(d+'/o')
    for n,k in enumerate(ks+[ks[-1]]*4): os.symlink(os.path.abspath(f'work/seq/{k:03d}.png'),f'{d}/i/{n:03d}.png')
    f=step*2;run('ffmpeg','-v','error','-y','-framerate','10','-i',d+'/i/%03d.png','-vf',f'minterpolate=fps={10*f}:{MC}','-start_number','0',d+'/o/%04d.png')
    return {ks[0]*2+j:f'{d}/o/{j:04d}.png' for j in range((len(ks)-1)*f+1)}
gap=next((k for k in range(131) if k+1 not in have),131)
jobs=[]
def split(a,b,step,name):   # potong supaya jalan paralel
    ks=list(range(a,b+1,step));n=max(1,len(ks)//22);c=len(ks)//n
    for q in range(n): jobs.append((ks[q*c:(q+1)*c+1 if q<n-1 else None],step,f'{name}{q}'))
if gap>=131: split(0,131,1,'a')
else:
    g=gap-gap%2;split(0,g,1,'a');split(g,130,2,'b');jobs.append(([130,131],1,'c'))
S={}
with ThreadPoolExecutor(4) as p:
    for r in p.map(lambda j:interp(*j),jobs): S.update(r)
for k in have: S[2*k]=f'work/seq/{k:03d}.png'
for q in glob.glob('work/half/*.png'): S[2*int(os.path.basename(q)[:3])+1]=q
assert sorted(S)==list(range(263)),[i for i in range(263) if i not in S]
F='/home/user/sorot/frames/';shutil.rmtree('work/webp',ignore_errors=True);os.makedirs('work/webp')
def c(i): run('ffmpeg','-v','error','-y','-threads','1','-i',S[i],'-vf','unsharp=3:3:0.45','-c:v','libwebp','-quality','84','-compression_level','4',f'work/webp/{i:03d}.webp')
with ThreadPoolExecutor(4) as p: list(p.map(c,range(263)))
shutil.rmtree(F,ignore_errors=True)
D='/home/user/sorot/film/';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
first=list(range(0,263,6));rest=[i for i in range(263) if i%6];P=[first]+[rest[j:j+22] for j in range(0,len(rest),22)]
for n,ix in enumerate(P): json.dump({'i':ix,'d':[base64.b64encode(open(f'work/webp/{i:03d}.webp','rb').read()).decode() for i in ix]},open(f'{D}{n}.json','w'))
print('real',len(have)+len(glob.glob('work/half/*.png')),'packs',len(P),round(sum(os.path.getsize(D+f) for f in os.listdir(D))/1e6,1),'MB')
