# Exemplo real (Pr. Rodrigo Alex, "Fidelidade não é só no domingo"): gera roteiro.json para gerar_premium.py
import json,sys,subprocess
sys.path.insert(0,'../ferramentas');from mk_rot import build
W=json.load(open('w_voz.json'));DUR=47.03          # W = [[palavra,inicio,fim],...] da voz já cortada
W[15]=["Oh",6.84,7.12];W[17]=["que",9.2,9.56]       # correções de transcrição
W+= [["Oh",45.36,45.66],["glória!",45.66,46.22]]
w=lambda i: round(W[i][1],3)
FIX={1:"minha, a",2:"sua",66:"no",13:"",14:"",67:"sábado",8:"Ele",10:"Ele",12:"Ele"}  # "" apaga palavra
FR=[(0,3),(4,8),(9,12),(15,16),(17,22),(23,27),(28,34),(40,44),(45,50),(51,53),(54,57),(58,60),(61,64),(65,67),(68,71),(72,79),(80,87),(106,107)]
EFX={35,88,98}     # onde entra efeito no lugar da legenda (brilho, cartão, digita)
Y=0.6
r={"base":"base.mp4","voz":"voz.wav","dur":DUR,"natural":True,"sombra":0.7,
   "cores":{"destaque":"#8CC8FF","ambar":"#F3F0E8"},          # cores tiradas do ambiente (palco azul, terno branco)
   "musica":"viral.wav","musica_abaixo_db":11,"rosto":[0.5,0.25],
   "arrobas_tela":{"textos":["@rodrigo_alex19","@pregue.oficial"],"y":0.775},"nomes":{"ele":"Ele","rodrigo":"Rodrigo"}}
WEAK={"tem","que","em","de","e","a","o","no","na","ao","para","eu","não"}
bl=build(W,FIX,FR,EFX,Y,emph=("v","c"))       # emph = classes de fonte da palavra final de cada frase (VARIAR por corte)
for b in bl:
    for l in b["linhas"]:
        for p in l["p"]:
            if len(p)>2 and p[0] in WEAK: p.pop()   # nunca destacar palavra fraca
r["blocos"]=bl
r["planos"]=[[0,1.0],[w(17),1.1],[w(40),1.0],[w(72),1.12],[w(98),1.0]]
dias=[("TERÇA",42,44),("QUARTA",47,50),("QUINTA",53,57),("SEXTA",60,64),("SÁBADO",67,71)]
r["gigante"]=[{"y":0.36,"tam":560,"fim":w(c+1)-0.05,"atras":True,"palavras":[[d,w(a)]]} for d,a,c in dias]
r["brilho"]=[{"w":"FIEL","t":w(39),"fim":w(40)-0.05,"y":Y,"pre":["mas amanhã, Rodrigo, seja",w(35)]}]
r["cartoes"]=[{"t0":w(88),"t1":w(98)-0.05,"tam":108,"linhas":[{"x":0,"p":[["eu venho",w(88),1.0,"s"]]},{"x":0,"p":[["para o culto",w(90),1.0,"s"]]},{"x":0,"p":[["porque eu",w(93),1.0,"s"],["já",w(95),1.2]]},{"x":0,"p":[["era fiel",w(96),1.45]]}]}]
r["digita"]=[{"texto":"A DEUS","t":w(98),"fim":w(106)-0.05,"y":Y-0.02,"passo":0.07}]
r["zooms"]=[{"t":0.0,"fim":w(15)-0.05,"k":1.07,"tipo":"push"},{"t":w(15),"k":1.06,"tipo":"pulso","tremor":5},
  {"t":w(98),"fim":w(106)-0.05,"k":1.1,"tipo":"push"},{"t":w(106),"k":1.08,"tipo":"pulso","tremor":7}]
r["flash"]=[w(15),w(106)];r["queima"]=[w(72)];r["clarao"]=[w(35),w(98)]
r["broll"]=[{"arq":"br/relogio.mp4","t0":w(23),"t1":round(W[27][2]+0.1,3)}]   # imagem de apoio 1080x1920
json.dump(r,open("roteiro.json","w"),ensure_ascii=False,indent=1)
