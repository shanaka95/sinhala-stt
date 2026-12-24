"""dl2.py: WorldSpeech si_lk (parliament, human transcripts, CC BY-NC 4.0) and YODAS2 si000 (YouTube with uploaded subtitles, CC BY 3.0) -> /workspace/stt/data2"""
from huggingface_hub import snapshot_download
for repo,pat,d in(("disco-eth/WorldSpeech",["data/si_lk/*","README.md"],"ws"),("espnet/yodas2",["data/si000/*"],"yodas")):
    snapshot_download(repo,repo_type="dataset",allow_patterns=pat,local_dir=f"/workspace/stt/data2/{d}",max_workers=4); print("got",repo,flush=True)
print("DL2DONE")
