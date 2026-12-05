import argparse,csv,json,sys

def profile(path,key):
    with open(path,newline='',encoding='utf-8-sig') as f:
        r=csv.DictReader(f)
        if not r.fieldnames or key not in r.fieldnames: raise ValueError(f'{path}: missing column {key!r}')
        vals=[(x.get(key) or '').strip() for x in r]
    counts={}
    for v in vals:
        if v: counts[v]=counts.get(v,0)+1
    return {'rows':len(vals),'empty':sum(not v for v in vals),'duplicates':{k:v for k,v in counts.items() if v>1},'keys':set(counts)}
def compare(a,b):
    x,y=a['keys'],b['keys']
    return {'matched_keys':len(x&y),'left_only':len(x-y),'right_only':len(y-x),'left_empty':a['empty'],'right_empty':b['empty'],'many_to_many_keys':sorted(k for k in x&y if k in a['duplicates'] and k in b['duplicates'])}
def main():
    p=argparse.ArgumentParser();p.add_argument('left');p.add_argument('right');p.add_argument('--left-key',required=True);p.add_argument('--right-key',required=True);a=p.parse_args()
    try: print(json.dumps(compare(profile(a.left,a.left_key),profile(a.right,a.right_key)),indent=2));return 0
    except (OSError,ValueError,csv.Error) as e: print('error:',e,file=sys.stderr);return 2
if __name__=='__main__': raise SystemExit(main())