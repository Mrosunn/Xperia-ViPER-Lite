#!/usr/bin/env python3
"""MroSung | Local assembly only. Supply your own matching dependencies."""
from pathlib import Path
import hashlib,json,zipfile,zlib,argparse
def digest(b):return hashlib.sha256(b).hexdigest()
def load(folder,component):
 p=folder/component['name']
 if not p.is_file():p=folder/p.name
 if not p.is_file():raise SystemExit('缺少: '+component['name'])
 b=p.read_bytes()
 if digest(b)!=component['sha256']:raise SystemExit('版本不匹配: '+component['name'])
 if component['method']==8:
  c=zlib.compressobj(component['level'],zlib.DEFLATED,-15)
  b=c.compress(b)+c.flush()
 if digest(b)!=component['payload']:raise SystemExit('压缩结果不同，请核对所需文件和 zlib 版本: '+component['name'])
 return b
def assemble(src,libs,output):
 with zipfile.ZipFile(src) as z:
  index=json.loads(z.read('REQUIRED.json'))
  name=index['name']
  assert Path(name).name==name and name.endswith(('.apk','.zip'))
  result=bytearray()
  for j,r in enumerate(index['local']):
   result+=z.read('part/%03d'%j)
   result+=load(libs,r)
  result+=z.read('part/%03d'%len(index['local']))
  if digest(result)!=index['sha256']:raise SystemExit('完整性检查失败，没有输出文件。')
  p=output/name
  output.mkdir(exist_ok=True,parents=True)
  if p.exists() and digest(p.read_bytes())!=index['sha256']:raise SystemExit('同名文件已存在，未覆盖。')
  if not p.exists():
   with p.open('xb')as f:f.write(result)
  print(name,index['sha256'])
if __name__=='__main__':
 a=argparse.ArgumentParser()
 a.add_argument('kit',type=Path)
 a.add_argument('dependencies',type=Path)
 a.add_argument('output',type=Path)
 p=a.parse_args()
 assemble(p.kit,p.dependencies,p.output)
