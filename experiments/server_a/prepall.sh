cd /workspace/stt/data; for s in dev-clean dev-other; do curl -sS --retry 5 -O https://www.openslr.org/resources/12/$s.tar.gz && tar xzf $s.tar.gz; rm -f $s.tar.gz; done
cd ..; python seg_omni.py && python prep.py && echo PREPDONE
