#!/usr/bin/env python3
"""Verifica orçamento dos GLBs da VRMed sem dependências externas.
Limites propostos são ESTIMATIVAS. Saída: 0 = aprovado, 1 = excedeu/erro, 2 = uso inválido.

No CI o modo padrão com --excecoes é "excecoes": modelos já conhecidos acima
do limite não quebram a integração até o prazo; um modelo novo acima do
limite, um arquivo inválido ou o prazo vencido falham.
"""
import argparse, base64, hashlib, json, math, os, struct, sys
from pathlib import Path
from urllib.parse import unquote

MIB = 1024 * 1024

# Por modelo: [limite de OK, limite máximo antes de Excede].
LIMITS = {
 "quest2": {
  "label":"Quest 2",
  "model":{"triangles":[100000,250000],"primitives":[20,40],"textureMiB":[64,128]},
  "scenes":{
   "visualizador":[400000,100,192],
   "comparacao":[450000,120,256],
   "sala":[500000,150,256],
   "arena":[500000,150,256],
   "duelo":[500000,150,256],
   "clinica":[450000,120,256],
  }},
 "quest3": {
  "label":"Quest 3",
  "model":{"triangles":[200000,450000],"primitives":[30,60],"textureMiB":[128,256]},
  "scenes":{
   "visualizador":[700000,200,320],
   "comparacao":[800000,220,384],
   "sala":[900000,250,384],
   "arena":[900000,250,384],
   "duelo":[900000,250,384],
   "clinica":[800000,220,384],
  }},
}

def scene_limit(device, scene, hz=72):
 if hz not in (72,90): raise ValueError("Frequência deve ser 72 ou 90.")
 if device=="quest2" and hz!=72: raise ValueError("Para o Quest 2, esta avaliação considera somente 72 Hz.")
 t,d,m=LIMITS[device]["scenes"][scene]
 f=72/hz
 return {"triangles":int(t*f),"drawCalls":int(d*f),"textureMiB":m}

PERFIS={
 "quest2-72":("quest2",72),
 "quest3-72":("quest3",72),
 "quest3-90":("quest3",90),
}

def model_limit(device,hz=72):
 if hz not in (72,90):raise ValueError("Frequência deve ser 72 ou 90.")
 if device=="quest2" and hz!=72:raise ValueError("Para o Quest 2, esta avaliação considera somente 72 Hz.")
 out={}
 for k,v in LIMITS[device]["model"].items():
  f=72/hz if k in ("triangles","primitives") else 1
  out[k]=[int(x*f) if f!=1 else x for x in v]
 return out

def image_info(b):
 if b[:8]==b"\x89PNG\r\n\x1a\n":
  w,h=struct.unpack(">II",b[16:24])
  alpha=b[25] in (4,6)
  o=8
  while o+12<=len(b):
   n=struct.unpack(">I",b[o:o+4])[0]; t=b[o+4:o+8]
   if t==b"tRNS": alpha=True
   if t in (b"IDAT",b"IEND"): break
   o+=12+n
  return dict(format="png",w=w,h=h,alpha=alpha)
 if b[:2]==b"\xff\xd8":
  i=2
  while i+8<len(b):
   if b[i]!=255: i+=1; continue
   while i<len(b) and b[i]==255:i+=1
   m=b[i];i+=1
   if m in (0xd8,0xd9,1) or 0xd0<=m<=0xd7:continue
   n=struct.unpack(">H",b[i:i+2])[0]
   if m in [0xc0,0xc1,0xc2,0xc3,0xc5,0xc6,0xc7,0xc9,0xca,0xcb,0xcd,0xce,0xcf]:
    h,w=struct.unpack(">HH",b[i+3:i+7])
    return dict(format="jpeg",w=w,h=h,alpha=False)
   if n<2:break
   i+=n
 if b[:4]==b"RIFF" and b[8:12]==b"WEBP":
  k=b[12:16]
  if k==b"VP8X":
   return dict(format="webp",w=1+int.from_bytes(b[24:27],"little"),h=1+int.from_bytes(b[27:30],"little"),alpha=bool(b[20]&16))
  if k==b"VP8L":
   v=int.from_bytes(b[21:25],"little")
   return dict(format="webp",w=(v&0x3fff)+1,h=((v>>14)&0x3fff)+1,alpha=bool(v&(1<<28)))
  if k==b"VP8 ":
   w,h=struct.unpack("<HH",b[26:30])
   return dict(format="webp",w=w&0x3fff,h=h&0x3fff,alpha=False)
 if b[:12]==b"\xabKTX 20\xbb\r\n\x1a\n":
  w,h,depth,layers,faces,levels=struct.unpack("<IIIIII",b[20:44])
  if depth or layers or faces>1:raise ValueError("KTX2 de cubo, array ou volume não suportado.")
  dfd,size=struct.unpack("<II",b[48:56])
  model=b[dfd+12] if dfd and dfd+13<=len(b) else 0
  # 143 aparece em arquivos antigos; o KTX-Software atual grava ETC1S como 163.
  encoding={143:"etc1s",163:"etc1s",166:"uastc"}.get(model)
  if not encoding:raise ValueError("KTX2 sem ETC1S/UASTC reconhecido.")
  alpha=False
  # No DFD, bytesPlane1 diferente de zero indica um segundo plano (alfa no ETC1S).
  if dfd and dfd+22<=len(b) and b[dfd+21]:
   alpha=True
  # channelType fica no quarto byte de cada amostra de 16 bytes; o nibble baixo é o canal.
  for o in range(dfd+24,min(dfd+size,len(b))-15,16):
   canal=b[o+3]&15
   if canal in (1,3,4,6,15):alpha=True
  return dict(format="ktx2",w=w,h=h,alpha=alpha,encoding=encoding,levels=levels)
 raise ValueError("Formato de imagem não reconhecido.")

def memory(w,h):
 rgba=etc=etca=uastc=0
 while True:
  blocks=math.ceil(w/4)*math.ceil(h/4)
  rgba+=w*h*4
  etc+=blocks*8
  etca+=blocks*16
  uastc+=blocks*16
  if w==1 and h==1:break
  w=max(1,w//2);h=max(1,h//2)
 return dict(rgba=rgba,etc=etc,etca=etca,uastc=uastc)

def inspect(file):
 file=Path(file);b=file.read_bytes()
 if len(b)<20 or b[:4]!=b"glTF" or struct.unpack("<I",b[4:8])[0]!=2:
  raise ValueError("GLB 2.0 inválido.")
 j=None;binary=b"";o=12
 while o+8<=len(b):
  n,t=struct.unpack("<II",b[o:o+8]);o+=8
  if o+n>len(b):raise ValueError("Chunk GLB truncado.")
  c=b[o:o+n];o+=n
  if t==0x4e4f534a:j=json.loads(c)
  elif t==0x004e4942:binary=c
 if j is None:raise ValueError("GLB sem JSON.")
 acc=j.get("accessors",[]);meshes=j.get("meshes",[]);nodes=j.get("nodes",[])
 totals=dict(triangles=0,primitives=0)
 def walk(i,ancestors):
  if i in ancestors:raise ValueError("Ciclo na hierarquia de nós.")
  n=nodes[i]
  if "mesh" in n:
   ext=n.get("extensions",{}).get("EXT_mesh_gpu_instancing")
   attrs=ext.get("attributes",{}) if ext else {}
   mult=acc[next(iter(attrs.values()))]["count"] if attrs else 1
   for p in meshes[n["mesh"]].get("primitives",[]):
    mode=p.get("mode",4)
    count=acc[p["indices"]]["count"] if "indices" in p else acc[p["attributes"]["POSITION"]]["count"]
    totals["primitives"]+=1
    if mode==4:totals["triangles"]+=(count//3)*mult
    elif mode in (5,6):totals["triangles"]+=max(0,count-2)*mult
  for c in n.get("children",[]):walk(c,ancestors|{i})
 scenes=j.get("scenes",[])
 if scenes:
  for n in scenes[j.get("scene",0)].get("nodes",[]):walk(n,set())
 unique={}
 for im in j.get("images",[]):
  if "bufferView" in im:
   v=j["bufferViews"][im["bufferView"]]
   if v.get("buffer",0)!=0:raise ValueError("Buffer externo não suportado.")
   s=v.get("byteOffset",0);data=binary[s:s+v["byteLength"]]
  elif "uri" in im:
   uri=im["uri"]
   if uri.startswith("data:") and ";base64," in uri:data=base64.b64decode(uri.split(",",1)[1])
   elif "://" in uri:raise ValueError("Imagem remota não pode ser verificada.")
   else:data=(file.parent/unquote(uri)).read_bytes()
  else:raise ValueError("Imagem sem dados.")
  h=hashlib.sha256(data).hexdigest()
  if h in unique:continue
  info=image_info(data)
  if info["w"]<=0 or info["h"]<=0:raise ValueError("Dimensão de imagem inválida.")
  mm=memory(info["w"],info["h"])
  etc=mm["etca"] if info["alpha"] else mm["etc"]
  current=mm["rgba"]
  if info["format"]=="ktx2":current=etc if info["encoding"]=="etc1s" else mm["uastc"]
  unique[h]=dict(**info,rgba=mm["rgba"],etc1s=etc,uastc=mm["uastc"],current=current)
 textures=list(unique.values())
 a=dict(bytes=len(b),**totals,imageEntries=len(j.get("images",[])),textureEntries=len(j.get("textures",[])),
        draco="KHR_draco_mesh_compression" in j.get("extensionsUsed",[]),textures=textures,
        license=(j.get("asset",{}).get("extras") or {}).get("license"))
 for k in ["rgba","etc1s","uastc","current"]:
  a[k]=sum(t[k] for t in textures)/MIB
 return a

NAMES={"triangles":"triângulos","primitives":"primitivas","textureMiB":"texturas"}
def classify(a,device,texture_key="current",hz=72):
 status=0;reasons=[]
 vals={"triangles":a["triangles"],"primitives":a["primitives"],"textureMiB":a[texture_key]}
 limites=model_limit(device,hz)
 for k,v in vals.items():
  ok,hard=limites[k]
  if v>hard:
   status=2;reasons.append(k)
  elif v>ok and status==0:status=1
 return {"status":["OK","Atenção","Excede"][status],"reasons":reasons}

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--raiz","--root",dest="root",default=".",help="Raiz do repositório VRMed2")
 p.add_argument("--dispositivo","--device",dest="device",choices=["todos"]+list(LIMITS),default="todos")
 p.add_argument("--frequencia",type=int,choices=[72,90],help="Se omitida, verifica todas as frequências previstas")
 p.add_argument("--relatorio","--report",dest="report",action="store_true",help="Somente relatório; não falha por excesso, mas falha em arquivo inválido")
 p.add_argument("--json",help="Salvar inventário JSON")
 p.add_argument("--cenas","--scenes",dest="scenes",help="Manifesto JSON opcional com combinações de modelos por cena")
 p.add_argument("--excecoes",help="JSON com lista de modelos ainda acima do limite e prazo de revisão")
 p.add_argument("--modo",choices=["bloqueante","aviso","excecoes"],default=None,
  help="bloqueante falha em qualquer excesso; aviso só relata; excecoes falha só em excesso novo ou prazo vencido")
 args=p.parse_args()
 if args.modo is None:
  args.modo = "aviso" if args.report else ("excecoes" if args.excecoes else "bloqueante")
 if args.modo=="aviso":
  args.report=True
 selecionados=[]
 for nome,(d,hz) in PERFIS.items():
  if (args.device=="todos" or args.device==d) and (args.frequencia is None or args.frequencia==hz):
   selecionados.append((nome,d,hz))
 if not selecionados:p.error("Combinação de dispositivo e frequência não prevista.")
 root=Path(args.root).resolve();pub=root/"public"
 if not pub.is_dir():p.error("Diretório public/ não encontrado.")
 results=[];exceeded=False;invalid=False
 # A meta de 90 FPS é desejável. Excesso apenas nessa meta bloqueia quando 90 Hz é solicitado explicitamente.
 def registrar_excesso(hz):
  nonlocal exceeded
  if hz==72 or args.frequencia==90:exceeded=True
 for file in sorted(pub.rglob("*")):
  if not file.is_file():continue
  rel=file.relative_to(root).as_posix()
  if file.suffix.lower()==".gltf":
   print("ERRO",rel+": converta glTF separado para GLB.",file=sys.stderr);invalid=True;continue
  if file.suffix.lower()!=".glb":continue
  try:
   a=dict(path=rel,**inspect(file))
  except Exception as e:
   print("ERRO",rel+":",str(e),file=sys.stderr);invalid=True;continue
  for nome,(d,hz) in PERFIS.items():a[nome]=classify(a,d,hz=hz)
  results.append(a)
  for nome,d,hz in selecionados:
   c=a[nome]
   if c["status"]=="Excede":
    registrar_excesso(hz)
    print(f'Excede ({LIMITS[d]["label"]}, {hz} Hz): {rel} — {a["triangles"]} triângulos, {a["primitives"]} primitivas, {a["current"]:.1f} MiB de texturas')
 if not results:
  print("ERRO: nenhum GLB válido encontrado.",file=sys.stderr);invalid=True

 if args.scenes:
  try:
   manifest=json.loads(Path(args.scenes).read_text())
   by={a["path"]:a for a in results}
   for cena in manifest["cenas"]:
    vals={"triangles":cena.get("triangulosAdicionais",0),"drawCalls":cena.get("chamadasDesenhoAdicionais",0),"textureMiB":cena.get("texturasAdicionaisMiB",0)}
    seen=set()
    for path in cena["modelos"]:
     a=by[path]
     vals["triangles"]+=a["triangles"];vals["drawCalls"]+=a["primitives"]
     if path not in seen:
      vals["textureMiB"]+=a["current"];seen.add(path)
    for nome,d,hz in selecionados:
     lim=scene_limit(d,cena["tipo"],hz)
     for k,v in vals.items():
      if v>lim[k]:
       registrar_excesso(hz)
       traducao={"triangles":"triângulos","drawCalls":"chamadas de desenho","textureMiB":"texturas (MiB)"}
       print(f'Excede: cena {cena["nome"]} ({LIMITS[d]["label"]}, {hz} Hz) — {traducao[k]}={v:.1f}, limite={lim[k]}')
  except Exception as e:
   print("ERRO no manifesto de cenas:",str(e),file=sys.stderr);invalid=True

 if args.json:Path(args.json).write_text(json.dumps(results,ensure_ascii=False,indent=2))
 for nome,d,hz in selecionados:
  cont={st:sum(a[nome]["status"]==st for a in results) for st in ["OK","Atenção","Excede"]}
  print(f'{len(results)} GLBs — {LIMITS[d]["label"]}, {hz} Hz: {cont["OK"]} OK, {cont["Atenção"]} Atenção, {cont["Excede"]} Excede.')

 excedeu_novo=False
 if args.excecoes:
  try:
   manifesto=json.loads(Path(args.excecoes).read_text())
   prazo=manifesto.get("prazo")
   entradas=manifesto.get("modelos") or []
   permitidos=set()
   campos_plano=("metaTriangulos","metaResolucaoTexturas","tecnica","dataAlvo")
   for entrada in entradas:
    if isinstance(entrada,str):
     raise ValueError(f"exceção sem responsável e plano: {entrada}")
    arquivo=entrada.get("arquivo")
    if not arquivo: raise ValueError("exceção sem campo arquivo")
    if not str(entrada.get("responsavel") or "").strip():
     raise ValueError(f"{arquivo}: falta responsável")
    plano=entrada.get("plano") or {}
    faltando=[c for c in campos_plano if plano.get(c) in (None,"")]
    if faltando:
     raise ValueError(f"{arquivo}: plano incompleto ({', '.join(faltando)})")
    permitidos.add(arquivo)
   atuais=set()
   for a in results:
    for nome,d,hz in selecionados:
     if a[nome]["status"]=="Excede" and (hz==72 or args.frequencia==90):
      atuais.add(a["path"])
   novos=sorted(atuais-permitidos)
   resolvidos=sorted(permitidos-atuais)
   vencido=False
   if prazo:
    from datetime import date
    vencido=date.today()>date.fromisoformat(prazo)
   if novos:
    excedeu_novo=True
    for caminho in novos:
     print(f"Excede sem exceção: {caminho}")
   if resolvidos:
    print("Exceções que já não excedem (podem sair da lista):", ", ".join(resolvidos))
   if vencido:
    print(f"Prazo das exceções vencido em {prazo}.")
    excedeu_novo=True
   elif prazo:
    print(f"Lista de exceções válida até {prazo}: {len(permitidos)} modelos.")
  except Exception as e:
   print("ERRO na lista de exceções:",str(e),file=sys.stderr);invalid=True

 if invalid:return 1
 if args.modo=="aviso" or args.report:return 0
 if args.modo=="excecoes":
  return 1 if excedeu_novo else 0
 if exceeded:return 1
 return 0

if __name__=="__main__":
 sys.exit(main())
