"""Profile CSV data or compute paired summaries. Writes JSON to stdout."""
import argparse,csv,json,math,statistics
from collections import Counter,defaultdict
from itertools import groupby

def number(x):
    n=float(x)
    if not math.isfinite(n): raise ValueError('Non-finite observation')
    return n

def profile(rows):
    result={}
    for k in rows[0]:
        col=[r[k] for r in rows if r[k]]
        item=dict(missing=len(rows)-len(col),distinct=len(set(col)),top=Counter(col).most_common(5))
        result[k]=item
        if not col: continue
        try: xs=sorted(map(number,col))
        except ValueError: continue
        lo,hi=xs[0],xs[-1]
        counts=[0]*10 if hi!=lo else [len(xs)]
        if hi!=lo:
            for x in xs: counts[min(9,int(10*(x-lo)/(hi-lo)))]+=1
        item.update(min=lo,max=hi,mean=statistics.mean(xs),median=statistics.median(xs),
                    bins=counts,bin_width=(hi-lo)/len(counts))
    return dict(rows=len(rows),columns=result)

def compare(rows,group,period,labels,value,metric):
    if labels[0]==labels[1]: raise ValueError('Select different periods')
    cells=defaultdict(list)
    missing=outside=0
    for r in rows:
        if not r[period] or not r[group] or not r[value]: missing+=1;continue
        if r[period] not in labels: outside+=1;continue
        cells[r[group],r[period]].append(number(r[value]))
    fn={'mean':statistics.mean,'median':statistics.median,'sum':sum}[metric]
    out=[];unmatched=[];counts={}
    for key in sorted({k for k,t in cells}):
        pair=[cells[key,t] for t in labels]
        counts[key]=list(map(len,pair))
        if not all(pair): unmatched.append(key);continue
        out.append([key,*map(fn,pair)])
    return dict(labels=labels,metric=metric,field=value,rows=out,counts=counts,missing=missing,outside=outside,unmatched=unmatched)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('csv')
    p.add_argument('--pair',nargs=5,metavar=('GROUP','PERIOD','FIRST','SECOND','VALUE'))
    p.add_argument('--metric',choices=['mean','median','sum'],default='mean')
    a=p.parse_args()
    with open(a.csv,encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        keys=reader.fieldnames
        if not keys or len(set(keys))!=len(keys): p.error('Missing or duplicate headers')
        rows=[]
        for r in reader:
            if None in r or None in r.values(): p.error('Malformed row '+str(reader.line_num))
            rows.append({k:v.strip() for k,v in r.items()})
    if not rows:p.error('Empty dataset')
    if a.pair:
        g,t,x,y,v=a.pair
        if not {g,t,v}<=set(keys):p.error('Unknown column')
        result=compare(rows,g,t,[x,y],v,a.metric)
    else: result=profile(rows)
    print(json.dumps(result,indent=2,allow_nan=False))
