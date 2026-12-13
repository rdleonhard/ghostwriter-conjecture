import json, os, subprocess, sys, time, zipfile, shutil
rows=json.load(open('targets.json'))
accs=[r['acc'] for r in rows]
os.makedirs('faa', exist_ok=True)
have={f[:-4] for f in os.listdir('faa') if f.endswith('.faa')}
todo=[a for a in accs if a not in have]
print(f"total={len(accs)} have={len(have)} todo={len(todo)}", flush=True)
CH=40
for i in range(0, len(todo), CH):
    chunk=todo[i:i+CH]
    body=json.dumps({"accessions":chunk,"include_annotation_type":["PROT_FASTA"]})
    zf=f"batch_{i}.zip"
    for attempt in range(3):
        p=subprocess.run(["curl","-sL","-m","600","-X","POST",
            "https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/download",
            "-H","Content-Type: application/json","-H","Accept: application/zip",
            "-d",body,"-o",zf,"-w","%{http_code}"],capture_output=True,text=True)
        code=p.stdout.strip()[-3:]
        if code=="200" and os.path.getsize(zf)>1000:
            break
        time.sleep(5*(attempt+1))
    else:
        print(f"FAILED chunk {i} code={code}", flush=True); continue
    try:
        with zipfile.ZipFile(zf) as z:
            for n in z.namelist():
                if n.endswith('protein.faa'):
                    acc=n.split('/data/')[1].split('/')[0]
                    with z.open(n) as src, open(f"faa/{acc}.faa","wb") as dst:
                        shutil.copyfileobj(src,dst)
    except Exception as e:
        print(f"ZIPERR {i}: {e}", flush=True)
    os.remove(zf)
    got=len([f for f in os.listdir('faa') if f.endswith('.faa')])
    print(f"chunk {i}: cumulative faa={got}", flush=True)
    time.sleep(0.6)
print("DONE downloads:", len([f for f in os.listdir('faa') if f.endswith('.faa')]), flush=True)
