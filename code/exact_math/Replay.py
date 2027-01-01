"""Offline end-to-end arithmetic checks, Python 3.12, standard library only."""
from pathlib import Path
import sys,subprocess,tempfile,hashlib,json,os,csv
from fractions import Fraction as F
from collections import Counter
if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):raise ValueError("Use ordinary Python with assertions enabled")
root=Path(__file__).resolve().parent
ans=[]
with tempfile.TemporaryDirectory(prefix="ijar_review_")as folder:
    d=Path(folder)
    for name in ('Graph','Cells','Four','Five','TwoFree','Direct','Tight','Small'):
        f=name+('.csv' if name in ('Graph','Cells','Four','Five','Tight')else '.txt')
        p=subprocess.run([sys.executable,'-B',str(root/(name+'.py'))]+([str(d)] if name=='Tight' else []),check=True,capture_output=True,cwd=d)
        actual=(d/f).read_bytes() if name=='Tight' else p.stdout.replace(b'\r\n',b'\n')
        original=(root.parent/'Results'/f).read_bytes()
        assert actual==original or actual.replace(b'\r\n',b'\n')==original.replace(b'\r\n',b'\n'),f
        if name=='Graph':
            records=list(csv.DictReader(actual.decode().splitlines()))
            assert len(records)==7400 and len({v['graph']for v in records})==37
            assert sum(v['tied']=='True' for v in records)==1480
            for v in records:
                e=F(100,3)+F(v['t0'])
                exceptional=v['budget']=='full cap' and v['H']=='3'
                floor=300-5*e if exceptional else 200*(300+e)/(350+e)
                assert F(v['optimal'])>=floor
                if v['class']=='leaf' and F(v['slack'])==F(50,3):assert F(v['optimal'])==floor
        ans.append(dict(file=f,byte_equal=actual==original,sha256=hashlib.sha256(original).hexdigest()))
print(json.dumps(ans,indent=2))
