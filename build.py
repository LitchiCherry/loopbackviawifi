from pathlib import Path
import io,tarfile,gzip
p=Path(__file__).resolve().parent
out=p/'dist';out.mkdir(exist_ok=True)
def archive(root):
 b=io.BytesIO()
 with tarfile.open(fileobj=b,mode='w',format=tarfile.GNU_FORMAT) as t:
  for f in sorted(root.rglob('*')):
   if f.is_dir():
    i=tarfile.TarInfo('./'+str(f.relative_to(root))+'/');i.type=tarfile.DIRTYPE;i.mode=0o755;i.mtime=1735689600;t.addfile(i);continue
   if not f.is_file():continue
   data=f.read_bytes();i=tarfile.TarInfo('./'+str(f.relative_to(root)))
   i.size=len(data);i.mtime=1735689600;i.uid=i.gid=0
   i.mode=0o755 if f.name in ('sidestore-loopback','postinst','prerm','postrm') and 'config' not in f.parts else 0o644
   t.addfile(i,io.BytesIO(data))
 return gzip.compress(b.getvalue(),mtime=0)
control=p/'control/control'
lines=control.read_text().splitlines()
version=next(x.split(': ',1)[1] for x in lines if x.startswith('Version:'))
size=(sum(f.stat().st_size for f in (p/'files').rglob('*') if f.is_file())+1023)//1024
control.write_text('\n'.join(('Installed-Size: '+str(size)) if x.startswith('Installed-Size:') else x for x in lines)+'\n')
members=[('debian-binary',b'2.0\n'),('control.tar.gz',archive(p/'control')),('data.tar.gz',archive(p/'files'))]
b=io.BytesIO()
with tarfile.open(fileobj=b,mode='w',format=tarfile.GNU_FORMAT) as t:
 for name,data in members:
  i=tarfile.TarInfo('./'+name);i.size=len(data);i.mode=0o644;i.mtime=1735689600;t.addfile(i,io.BytesIO(data))
f=out/('luci-app-sidestore-loopback_'+version+'_all.ipk')
f.write_bytes(gzip.compress(b.getvalue(),mtime=0));print(f)
