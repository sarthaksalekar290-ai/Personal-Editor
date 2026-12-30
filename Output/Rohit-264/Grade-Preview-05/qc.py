from movie import *
def ffget(path,opts):
 return sp.check_output([ff,'-nostdin','-v','error','-xerror','-i',str(path)]+opts+['-'])
data=ffget(final,['-map','0:v:0','-an','-c:v','copy','-f','framehash','-hash','sha256']).decode()
pkts=[list(map(int,l.split(',')[:4])) for l in data.splitlines() if not l.startswith('#')]
print([l for l in data.splitlines() if l.startswith('#tb')],len(pkts),pkts[0],pkts[-1],sum(x[3] for x in pkts))
def samples(media,af):
 a=ffget(media,['-vn','-af',af,'-ac','2','-ar','48000','-f','f32le'])
 return np.frombuffer(a,'float32')[:480000]
aud=samples(final,'anull')
ori=samples(V/'Mix-V4.wav',f'atrim=start_sample={n0}:end_sample={n0+240000}')
print('sample count',len(aud)//2,'corr',np.corrcoef(ori,aud)[0,1],'peak',np.abs(aud).max())
sp.run([ff,'-y','-nostdin','-v','error','-xerror','-i',str(final),'-vn','-ar','16000','-ac','1','-b:a','64k',str(D/'sound.mp3')],check=True)
ids=[0,28,53,80,84,86,90,113,130,141,146,149]
sheet=ffget(final,['-an','-vf',"select='"+'+'.join('eq(n,%d)'%v for v in ids)+"',scale=234:416:flags=lanczos,tile=4x3:padding=2:color=black",'-frames:v','1','-q:v','2','-codec:v','mjpeg','-f','image2pipe'])
(D/'qc.jpg').write_bytes(sheet)
assert len(pkts)==150 and sum(x[3] for x in pkts)==150000 and np.corrcoef(ori,aud)[0,1]>.99
print(final.name,final.stat().st_size)
