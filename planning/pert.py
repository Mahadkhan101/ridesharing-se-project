acts=[('A','Review M1/M2 and M3 brief','-',1,1,2),('B','Context diagram & DFD','A',1,2,3),('C','Sequence diagrams','A',1,2,3),
('D','State machine diagrams','A',1,1,2),('E','Architecture design','B',1,2,3),('F','Test plan & test cases','C,D',1,2,4),
('G','GitHub repository & commits','A',1,1,2),('H','Project planning report','E,F',1,1,2),('I','Compile, review & submit','G,H',1,1,2)]
import json
te={};ES={};EF={}
for a,n,p,o,m,pp in acts:
    te[a]=round((o+4*m+pp)/6,2)
    preds=[] if p=='-' else p.split(',')
    ES[a]=max([EF[x] for x in preds],default=0); EF[a]=round(ES[a]+te[a],2)
end=max(EF.values()); LF={};LS={}
for a,n,p,o,m,pp in reversed(acts):
    succ=[x[0] for x in acts if a in x[2].split(',')]
    LF[a]=min([LS[s] for s in succ],default=end); LS[a]=round(LF[a]-te[a],2)
rows=[]
for a,n,p,o,m,pp in acts:
    rows.append(dict(id=a,name=n,pred=p,o=o,m=m,p=pp,te=te[a],ES=ES[a],EF=EF[a],LS=LS[a],LF=LF[a],slack=round(LS[a]-ES[a],2)))
json.dump(dict(rows=rows,end=end),open('/home/claude/m3/pert.json','w'),indent=1)
for r in rows: print(r)
print(end)
# dot
L=['digraph G { rankdir=LR; nodesep=0.5; ranksep=0.7; node [shape=box, style="rounded,filled", fontname="Arial", fontsize=10, width=1.6]; edge [color="#333333"];',
 'S [label="Start", shape=circle, fillcolor="#DDDDDD", width=0.6, fixedsize=true]; T [label="End", shape=circle, fillcolor="#DDDDDD", width=0.6, fixedsize=true];']
for r in rows:
    crit=r['slack']==0
    L.append('%s [fillcolor="%s", penwidth=%s, label=<<b>%s</b>: %s<br/>te = %.2f days<br/>ES %.2f | EF %.2f<br/>LS %.2f | LF %.2f<br/>slack %.2f>];'%(r['id'],'#FBE3E3' if crit else '#E8F1FB','2.2' if crit else '1',r['id'],r['name'].replace('&','&amp;'),r['te'],r['ES'],r['EF'],r['LS'],r['LF'],r['slack']))
crit={r['id'] for r in rows if r['slack']==0}
for r in rows:
    preds=['S'] if r['pred']=='-' else r['pred'].split(',')
    for p in preds:
        c= (p=='S' or p in crit) and r['id'] in crit
        L.append('%s -> %s [%s];'%(p,r['id'],'color="#C0392B", penwidth=2.2' if c else ''))
L.append('I -> T [color="#C0392B", penwidth=2.2]; }')
open('/home/claude/m3/diagrams/pert.dot','w').write('\n'.join(L))
