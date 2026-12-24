# aug_test.py: the new augmentation keeps length, stays finite, and changes the audio
import random,numpy as np,sys; sys.argv=["x"]; import train
r=random.Random(1); a=(np.sin(np.arange(48000)/20)*.3).astype("f4"); assert train.bank(), "noise bank missing"
for i in range(300):
    b=train.real(a.copy(),r); assert len(b)==len(a) and np.isfinite(b).all() and b.dtype==np.float32,(i,len(b),b.dtype)
print("aug ok, changed", sum(not np.allclose(train.real(a.copy(),r),a) for _ in range(50)),"of 50")
