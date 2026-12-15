import json,re
def build(W,FIX,FR,EFX_STARTS,Y=0.62,emph=("g","c","v","o","i")):
    """FR: lista de (a,b) frases. Retorna blocos."""
    pal=lambda i: FIX.get(i, re.sub(r"[.,!?]","",W[i][0]).lower())
    w=lambda i: round(W[i][1],3)
    blocos=[];k=0
    for n,(a,b) in enumerate(FR):
        idx=list(range(a,b+1))
        if len(idx)>3:
            h=(len(idx)+1)//2; L=[idx[:h],idx[h:]]
        else: L=[idx]
        nxt=b+1
        fim=w(nxt)-0.05 if nxt<len(W) else None
        if nxt in EFX_STARTS or (n+1<len(FR) and FR[n+1][0]!=nxt) or nxt>=len(W):
            fim=min(fim if fim else 1e9, W[b][2]+1.0)
        linhas=[]
        for j,l in enumerate(L):
            p=[]
            for i in l:
                if pal(i)=="": continue
                c=emph[k%len(emph)] if i==b else ""
                p.append([pal(i),w(i)]+([c] if c else []))
            linhas.append({**({"x":[-0.2,0.2][j]} if len(L)>1 else {}),"p":p})
        k+=1
        blocos.append({"y":Y,"fim":round(fim,3),"linhas":linhas})
    return blocos
