import subprocess, numpy as np, json, sys
def frames(path, w=320, h=176):
    p = subprocess.run(["ffmpeg","-v","error","-i",path,"-vf",f"scale={w}:{h}","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8)
    return a.reshape(-1, h, w).astype(np.float32)
lens=[305,345,409,265,241,385,177,249,97,329,409,425,265,241,177]
out={}
for name in ["joined_with_anchor","joined_without_anchor"]:
    F=frames(f"{name}.mp4")
    d=np.abs(np.diff(F,axis=0)).mean(axis=(1,2))
    out[name]={"n":len(F),"median_step":float(np.median(d))}
    # top 14 peaks
    idx=np.argsort(d)[::-1][:20]
    out[name]["top"]=sorted([(int(i),round(float(d[i]),2)) for i in idx])
    np.save(f"d_{name}.npy",d)
print(json.dumps(out,indent=0))
cs=np.cumsum(lens); print(list(cs))
