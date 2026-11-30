"""Write deterministic ZIP and relative SHA-256 manifests for the frozen study."""
import hashlib,sys,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
OLD=D.parent/'keyed-saddle94'
def digest(data):return hashlib.sha256(data).hexdigest()
def checks(rows):
 return ''.join(f'{digest(data)}  {name}\n' for name,data in sorted(rows.items())).encode()
def main(dest):
 local={p.name:p.read_bytes() for p in D.iterdir() if p.suffix in {'.py','.sh','.json','.md'}}
 (D/'SHA256SUMS').write_bytes(checks(local))
 old_names=[line.split('  ',1)[1] for line in (OLD/'SHA256SUMS').read_text().splitlines()]
 paths=[OLD/'SHA256SUMS']+[OLD/n for n in old_names]+[D/'SHA256SUMS']+[D/n for n in local]+[ROOT/'graft_report_kinigami.md']
 rows={p.relative_to(ROOT).as_posix():p.read_bytes() for p in paths}
 rows['SHA256SUMS']=checks(rows)
 with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as out:
  for name,data in sorted(rows.items()):
   info=zipfile.ZipInfo(name,(1980,1,1,0,0,0));info.create_system=3
   info.external_attr=(0o100755 if name.endswith('.sh') else 0o100644)<<16
   out.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
 print(f'{len(rows)-1} checksummed archive members; SHA256 {digest(Path(dest).read_bytes())}')
if __name__=='__main__':main(sys.argv[1])
