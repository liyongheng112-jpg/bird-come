"""Read-only GLB 2.0 JSON inventory. No external file, texture or geometry decoding."""
import json,struct,hashlib
from pathlib import Path
import argparse
lang = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
lang.add_argument('--lang', choices=['zh','en'], default='zh', help='Language / 语言')
english = lang.parse_known_args()[0].lang == 'en'
parser = argparse.ArgumentParser(parents=[lang], description='Inspect a GLB file' if english else '清点 GLB 文件')
parser.add_argument('path', type=Path)
args = parser.parse_args()
b=args.path.read_bytes()
invalid='Invalid GLB 2.0 header or length' if english else 'GLB 2.0 文件头或长度异常'
if len(b)<20:raise SystemExit(invalid)
magic,version,length,n,tag=struct.unpack_from('<4sIII4s',b)
if (magic,version,length,tag)!=(b'glTF',2,len(b),b'JSON') or n+20>length:raise SystemExit(invalid)
j=json.loads(b[20:20+n])
prims=[p for m in j.get('meshes',[]) for p in m['primitives']]
acc=j.get('accessors',[])
def tris(p):
 k=p['indices'] if 'indices' in p else p['attributes']['POSITION']
 num=acc[k]['count'];mode=p.get('mode',4)
 return num//3 if mode==4 else max(0,num-2) if mode in (5,6) else 0
clips=[];warnings=[];names=set()
for a in j.get('animations',[]):
 name=a.get('name','')
 if not name or name in names:warnings.append(('Empty or duplicate clip name ' if english else '空名或同名片段 ')+name)
 names.add(name)
 times=[acc[s['input']] for s in a['samplers']]
 duration=None
 if times and all('max' in t and 'min' in t for t in times):
  duration=round(max(t['max'][0] for t in times)-min(t['min'][0] for t in times),6)
 else:warnings.append(('Incomplete time range ' if english else '无完整时间范围 ')+name)
 clips.append(dict(name=name,seconds=duration,weights=sum(c['target']['path']=='weights' for c in a['channels'])))
morph=sum(bool(p.get('targets')) for p in prims)
if morph and not any(c['weights'] for c in clips):warnings.append(('Morph targets without weight tracks. Check whether animation is expected' if english else '存在形态键但无权重动画；确认是否应随动作变形'))
if any('WEIGHTS_1' in p['attributes'] for p in prims):warnings.append(('Additional weight sets found. Check bone influences per vertex' if english else '发现额外权重集合，请核对单点影响骨数'))
print(json.dumps(dict(sha256=hashlib.sha256(b).hexdigest(),bytes=length,meshes=len(j.get('meshes',[])),
 primitives=len(prims),triangles=sum(map(tris,prims)),morphPrimitives=morph,
 jointsPerSkin=[len(s['joints']) for s in j.get('skins',[])],materials=len(j.get('materials',[])),
 images=len(j.get('images',[])),extensionsRequired=j.get('extensionsRequired',[]),
 clipCount=len(clips),clips=clips,warnings=warnings),ensure_ascii=False,indent=2))
