import re,unicodedata,functools,cmudict
CMU=cmudict.dict()
def norm(s):
    s=unicodedata.normalize("NFC",s or "").lower()
    s=re.sub("[\u200b-\u200d\ufeff]","",s)
    return " ".join("".join(c if unicodedata.category(c)[0] in"LMN" else " " for c in s).split())
# script-blind key: consonant skeleton, so "playstation" and its Sinhala spelling compare equal-ish
_S={}
for cs,k in [("කඛ","k"),("ගඝඟ","g"),("ඞංඤණනඥ","n"),("චඡ","c"),("ජඣඦ","j"),("ටඨතථ","t"),("ඩඪඬදධඳ","d"),("පඵ","p"),("බභඹ","b"),("මඹ","m"),("ය","y"),("ර","r"),("ලළ","l"),("ව","v"),("ශෂස","s"),("හඃ","h"),("ෆ","f")]:
    for c in cs:_S.setdefault(c,k)
_P=dict(K="k",G="g",N="n",NG="n",CH="c",JH="j",T="t",TH="t",D="d",DH="d",P="p",B="b",M="m",Y="y",R="r",L="l",W="v",V="v",S="s",SH="s",Z="s",ZH="s",HH="h",F="f")
@functools.lru_cache(None)
def _en(w):
    if w in CMU: return "".join(_P.get(p.rstrip("012"),"") for p in CMU[w][0])
    for a,b in [("ph","f"),("sh","s"),("ch","c"),("th","t"),("ck","k"),("qu","kv"),("x","ks"),("ng","n")]: w=w.replace(a,b)
    return "".join({"q":"k","w":"v","z":"s"}.get(c,c) for c in w if c not in"aeiou")
def skel(s):
    o=[]
    for w in re.findall(r"[a-z]+|[\u0d80-\u0dff]+|\d+",norm(s)): o.append(_en(w) if w[0].isascii() and w.isalpha() else w if w.isdigit() else "".join(_S.get(c,"") for c in w))
    return re.sub(r"(.)\1+",r"\1","".join(o).replace("r","").replace("y",""))
if __name__=="__main__":
    assert norm("ප්\u200dරධාන, OK!")=="ප්රධාන ok"; assert skel("playstation")==skel("ප්ලේස්ටේෂන්"),(skel("playstation"),skel("ප්ලේස්ටේෂන්")); assert skel("community")==skel("කොමියුනිටි"); print("ok")
