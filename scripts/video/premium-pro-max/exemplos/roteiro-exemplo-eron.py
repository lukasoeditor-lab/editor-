import json,sys,subprocess
sys.path.insert(0,'/home/user/work/p9/tools');from mk_rot import build
W=json.load(open('w_voz.json'));DUR=53.23
w=lambda i: round(W[i][1],3)
FIX={63:"mais",79:"Deus",0:"é"}
FRall=[(0,7),(8,14),(15,18),(19,27),(28,33),(34,36),(37,39),(40,43),(45,48),(50,53),(55,59),(60,64),(65,67),(68,71),(72,77),(78,82),(83,86),(87,91),(92,96),(97,102),(103,107),(108,112),(113,117)]
TIRA={0,2,10,11,17,18}
FR=[p for k,p in enumerate(FRall) if k not in TIRA]
EFX={2,5,15,44,49,54,55,65,87,91,92,97,113,118}
Y=0.58
r={"base":"base.mp4","voz":"voz.wav","dur":DUR,"natural":True,"sombra":0.7,
   "cores":{"destaque":"#9FAFFF","ambar":"#E3E7FF"},
   "musica":"/home/user/work/mus_deeppain_limpa.wav","musica_abaixo_db":10,"rosto":[0.5,0.2],
   "arrobas_tela":{"textos":["@eron_cruz","@pregue.oficial"],"y":0.775}}
r["blocos"]=build(W,FIX,FR,EFX,Y)
C=json.load(open('cortes.json'))
r["planos"]=[[t,[1.0,1.12][k%2]] for k,t in enumerate(C)]
r["digita"]=[{"texto":"MEDO DO NÃO","t":w(5),"fim":w(8)-0.05,"y":Y-0.02,"passo":0.06,"sat":[["é que você tem muito",w(0),"ne"]]},
  {"texto":"TODA RESISTÊNCIA","t":w(118),"fim":DUR,"y":Y-0.02,"passo":0.05}]
r["brilho"]=[{"w":"PERSISTÊNCIA","t":w(18),"fim":w(19)-0.05,"y":Y,"pre":["com a tua",w(15)]},
  {"w":"PERSISTA","t":w(91),"fim":w(92)-0.05,"y":Y,"pre":["eu quero que você",w(87)]}]
r["gigante"]=[{"y":0.4,"fim":w(45)-0.05,"atras":True,"palavras":[["MARIDO?",w(44)]]},
  {"y":0.4,"fim":w(50)-0.05,"atras":True,"palavras":[["CASAMENTO?",w(49)]]},
  {"y":0.4,"fim":w(55)-0.05,"atras":True,"palavras":[["FILHO?",w(54)]]}]
r["citacao"]=[{"fim":w(65)-0.05,"y":0.42,"linhas":[["“já lavei as mãos,",w(55)],["pastor.",w(59)],["não tem jeito",w(60)],["mais não”",w(63)]]}]
r["pb"]=[[w(55),w(65)-0.05]]
r["cartoes"]=[{"t0":w(92),"t1":w(97)-0.05,"tam":105,"linhas":[{"x":0,"p":[["a",w(93),1.0,"s"],["persistência",w(94),1.25]]},{"x":0.6,"p":[["quebra",w(95),1.0,"s"]]},{"x":0,"p":[["resistência",w(96),1.4]]}]}]
r["zooms"]=[{"t":0.0,"fim":w(8)-0.05,"k":1.08,"tipo":"push"},{"t":w(44),"k":1.06,"tipo":"pulso","tremor":5},
  {"t":w(49),"k":1.06,"tipo":"pulso","tremor":5},{"t":w(54),"k":1.08,"tipo":"pulso","tremor":7},
  {"t":w(97),"fim":w(113)-0.05,"k":1.1,"tipo":"push"},{"t":w(113),"fim":DUR,"k":1.12,"tipo":"push"}]
r["flash"]=[w(5),w(54)];r["queima"]=[w(40),w(97)];r["clarao"]=[w(87),w(118)]
B=lambda a,t0,t1,**k: {"arq":"br/"+a+".mp4","t0":round(t0,3),"t1":round(t1,3),**k}
r["broll"]=[B("ansioso",w(22),W[27][2]+0.15),B("mulher",w(28),w(37)-0.05),B("loja",w(66),w(72)-0.05),
 B("empresario",w(72),w(72)+1.98),B("igreja",w(78),w(78)+2.78)]
for b in r["broll"]:
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',b['arq']]))
    assert 0.8<b["t1"]-b["t0"]<=d+0.01,(b,d)
json.dump(r,open("roteiro.json","w"),ensure_ascii=False,indent=1)
for b in r['blocos']: print(b['linhas'][0]['p'][0][1],b['fim'],' / '.join(' '.join(p[0] for p in l['p']) for l in b['linhas']))
