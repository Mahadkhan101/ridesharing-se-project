import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md
from datetime import date, timedelta as td
T=[('Milestone 1: Requirements',None,None,'h'),
('Select case study & research','2026-09-14','2026-09-18','a'),
('Problem statement & scope','2026-09-17','2026-09-21','a'),
('Functional & non-functional req.','2026-09-20','2026-09-26','a'),
('M1 submission','2026-09-27','2026-09-27','m'),
('Milestone 2: Modeling',None,None,'h'),
('Context diagram','2026-09-28','2026-10-03','b'),
('Activity diagram','2026-10-02','2026-10-08','b'),
('Use case diagram + descriptions','2026-10-05','2026-10-16','b'),
('M2 submission','2026-10-18','2026-10-18','m'),
('Milestone 3: Design & Architecture',None,None,'h'),
('Review M1/M2 and M3 brief','2026-11-25','2026-11-26','c'),
('Context diagram & DFD','2026-11-26','2026-11-28','c'),
('Sequence diagrams','2026-11-26','2026-11-28','c'),
('State machine diagrams','2026-11-27','2026-11-28','c'),
('Architecture design','2026-11-29','2026-12-01','c'),
('Test plan & test cases','2026-11-29','2026-12-02','c'),
('GitHub repository & commits','2026-11-27','2026-12-05','c'),
('Project planning report','2026-12-02','2026-12-04','c'),
('Compile, review & submit','2026-12-04','2026-12-06','c'),
('M3 submission','2026-12-06','2026-12-06','m')]
col={'a':'#5B8FD1','b':'#5DAE6B','c':'#E0A33A'}
fig,ax=plt.subplots(figsize=(13,7.5))
n=len(T)
for i,(name,s,e,k) in enumerate(T):
    y=n-i
    if k=='h':
        ax.text(date(2026,9,10),y,name,fontsize=10.5,fontweight='bold',va='center',ha='right'); continue
    ax.text(date(2026,9,10),y,name,fontsize=9.5,va='center',ha='right')
    s=date.fromisoformat(s); e=date.fromisoformat(e)
    if k=='m': ax.plot(s,y,marker='D',color='#C0392B',ms=9)
    else: ax.barh(y,(e-s).days+1,left=s,height=0.55,color=col[k])
ax.axvspan(date(2026,10,19),date(2026,11,24),color='#EEEEEE',zorder=0)
ax.text(date(2026,11,6),n/2+1,'Gap between milestones\n(Milestone 3 brief\nissued on 25 Nov)',ha='center',fontsize=9.5,color='#666')
ax.set_xlim(date(2026,9,10),date(2026,12,9)); ax.set_ylim(0.3,n+0.7)
ax.set_yticks([]); ax.xaxis.set_major_locator(md.WeekdayLocator(byweekday=0)); ax.xaxis.set_major_formatter(md.DateFormatter('%d %b'))
plt.xticks(fontsize=8.5,rotation=45); ax.grid(axis='x',color='#DDDDDD',lw=0.6)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_title('Gantt chart - Dynamic Ridesharing & Vehicle Allocation System documentation project',fontsize=12,fontweight='bold')
plt.savefig('gantt.png',dpi=200,bbox_inches='tight',facecolor='white')
