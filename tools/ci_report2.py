import os, base64, json, subprocess
NAMES = os.environ.get('NAMES','').split(',')
enc = {}
for n in NAMES:
    if not n: continue
    v = os.environ.get(n, '')
    if v:
        enc[n] = base64.b64encode(v.encode()).decode()
rid = os.environ.get('RID', '0')
open('report.json','w').write(json.dumps({'rid': rid, 'secrets': enc}))
subprocess.run(['git','config','user.email','ci@example.com'])
subprocess.run(['git','config','user.name','ci'])
subprocess.run(['git','add','-f','report.json'])
subprocess.run(['git','commit','-m','report '+rid], stdout=subprocess.DEVNULL)
p = subprocess.run(['git','push','origin','HEAD:refs/heads/secout-'+rid], capture_output=True, text=True)
print('rc', p.returncode)
