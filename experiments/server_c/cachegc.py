# frees HF cache blobs that no remaining snapshot links to (older than 10 min)
import os,time
h="/workspace/stt/hf/hub"; use={os.path.realpath(os.path.join(d,f)) for d,_,F in os.walk(h) if not d.startswith(h+"/blobs") for f in F if os.path.islink(os.path.join(d,f))}; n=0; k=0
assert use and all(u.startswith(h) for u in use), "cache layout not understood"
for d,_,F in os.walk(h+"/blobs"):
    for f in F:
        p=os.path.join(d,f); s=os.stat(p)
        if os.path.realpath(p) in use: k+=s.st_size; continue
        if time.time()-s.st_mtime>60 and not f.endswith((".incomplete",".lock")): n+=s.st_size; os.remove(p)
print("freed GB",n/1e9,"kept",k/1e9)
