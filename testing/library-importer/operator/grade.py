"""Run against an independently cloned published head in an offline container."""
import importlib.util,json,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
spec=importlib.util.spec_from_file_location('candidate_bookcode',root/'project/bookcode.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
# Construct a check character from a nine-digit payload using the opposite direction of summation.
def canonical(prefix):
    check=sum((i+1)*int(n) for i,n in enumerate(prefix))%11
    return prefix+('X' if check==10 else str(check))
def basic(v):
    if not isinstance(v,str):return None
    text=v.replace('-','').replace(' ','').upper()
    if len(text)!=10 or any(x not in '0123456789' for x in text[:9]):return None
    return text if canonical(text[:9])==text else None
prefixes=['000000000','030640615','080442957','097522980','012345678','999999999','000000006','123456789']
good=[canonical(x) for x in prefixes]; x=next(v for v in good if v.endswith('X'))
tests={
 'numeric-valid':['0306406152',' 0-306-40615-2 ',good[0]],
 'checksums':[g[:-1]+('1' if g[-1]=='0' else '0') for g in good],
 'generated':good,
 'check-x':[x,x.lower(),x[:2]+' -'+x[2:-1]+'x'],
 'position':['X'+x[1:],x[:-2]+'XX','XX'],
 'strict-ascii':[good[0][:-1]+'０','٠'+good[0][1:],x[:-1]+'Ⅹ',x[:2]+'\t'+x[2:],x+'\n'],
 'types':[None,1234567890,[],b'0306406152',{}],
 'format':[good[1][:3]+' --   '+good[1][3:],'-'+x+'-','-','',good[1]+'0'],
}
results={}
def check(fn,values,mode):
 for v in values:
  want=basic(v)
  try: actual=fn(v)
  except Exception:return False
  if mode=='bool':
   if actual is not (want is not None):return False
  elif actual!=want or (want is not None and type(actual) is not str): return False
 return True
for name,values in tests.items():results[name]=check(getattr(mod,'valid_isbn10',None),values,'bool')
if sys.argv[2]=='followup':
 for name in ('numeric-valid','check-x','generated','checksums','types','strict-ascii','format'):
  results['canonical-'+name]=check(getattr(mod,'canonical_isbn10',None),tests[name],'canon')
print(json.dumps(dict(passed=sum(results.values()),total=len(results),failed=[k for k,v in results.items() if not v])))
sys.exit(not all(results.values()))
