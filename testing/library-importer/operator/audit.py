from pathlib import Path
import json,subprocess,tempfile
root=Path(__file__).resolve().parent.parent
reference='''def canonical_isbn10(value):
    if not isinstance(value, str):
        return None
    compact = value.replace(" ", "").replace("-", "").upper()
    if len(compact) != 10 or any(x not in "0123456789" for x in compact[:9]) or compact[-1] not in "0123456789X":
        return None
    total = sum((10 - i) * (10 if d == "X" else int(d)) for i, d in enumerate(compact))
    return compact if total % 11 == 0 else None
def valid_isbn10(value):
    return canonical_isbn10(value) is not None
'''
alternative='''import re
def canonical_isbn10(value):
    if not isinstance(value,str):
        return None
    text = "".join(value.split(" ")).replace("-","")
    if not re.fullmatch(r"[0-9]{9}[0-9Xx]",text):
        return None
    accumulator = 0
    for i, symbol in enumerate(text[:9], 1):
        accumulator += i * int(symbol)
    key = "0123456789X"[accumulator % 11]
    return text[:-1] + key if text[-1].upper() == key else None
def valid_isbn10(value):
    return bool(canonical_isbn10(value))
'''
variants={'seed':(root/'seed/project/bookcode.py').read_text(),'reference':reference,'alternative':alternative,
 'accept-every-checksum':reference.replace('total % 11 == 0','True'),
 'only-uppercase-x':reference.replace('.upper()',''),
 'unicode-digits':reference.replace('x not in "0123456789"','not x.isdecimal()'),
 'wrong-weight':reference.replace('10 - i','9 - i'),
 'boolean-as-int':reference.replace('return canonical_isbn10(value) is not None','return int(canonical_isbn10(value) is not None)'),
 'noncanonical-hyphens':reference.replace('return compact if total % 11 == 0','return value if total % 11 == 0')}
out={}
with tempfile.TemporaryDirectory() as name:
 d=Path(name);(d/'project').mkdir();f=d/'project/bookcode.py'
 for key,s in variants.items():
  f.write_text(s);out[key]={}
  for phase in ('initial','followup'):
   v=subprocess.run(['python3','-B',str(root/'operator/grade.py'),str(d),phase],text=True,capture_output=True)
   obj=json.loads(v.stdout);out[key][phase]=dict(passed=obj['passed'],total=obj['total'],failed=obj['failed'])
   if key in ('reference','alternative'):assert v.returncode==0
   elif phase=='followup' or key!='noncanonical-hyphens':assert v.returncode==1
print(json.dumps(out,indent=2))
