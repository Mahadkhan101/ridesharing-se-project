import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams['font.family']='DejaVu Sans'
fig,ax=plt.subplots(figsize=(13,9.6)); ax.set_xlim(0,13); ax.set_ylim(0,9.6); ax.axis('off')
def layer(x,y,w,h,fc,ec,title,ls='-'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.15",fc=fc,ec=ec,lw=1.6,ls=ls))
    ax.text(x+0.2,y+h-0.28,title,fontsize=11.5,fontweight='bold',va='center',color='#222')
def box(x,y,w,h,t,fc='white',fs=10):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.08",fc=fc,ec='#333',lw=1))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs)
def arrow(x1,y1,x2,y2,t='',both=True,ls='-'):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='<|-|>' if both else '-|>',color='#333',lw=1.4,ls=ls))
    if t: ax.text((x1+x2)/2+0.12,(y1+y2)/2,t,fontsize=9,va='center',color='#333')
# presentation
layer(0.2,8.0,9.6,1.45,'#EAF2FB','#6A8FBF','1. PRESENTATION LAYER   (each app follows MVC: View screens + Controller)')
for i,t in enumerate(['Passenger App\n(mobile)','Driver App\n(mobile)','Admin Dashboard\n(web)']):
    box(0.6+i*3.1,8.15,2.6,0.8,t)
# gateway
box(0.2,7.05,9.6,0.6,'API Gateway  -  login check (authentication), routing of requests, HTTPS encryption',fc='#F2F2F2',fs=10)
arrow(5,8.0,5,7.65)
# business
layer(0.2,3.55,9.6,3.15,'#EAF6EA','#6AAF6A','2. BUSINESS LOGIC LAYER   (application services = Model logic)')
svc=['Account\nService','Ride Request\nService','Matching &\nSharing Service','Fare & Surge\nService','Payment\nService',
     'Location &\nNavigation','Notification\nService','Rating &\nHistory Service','Vehicle\nManagement','Monitoring &\nReports']
for i,t in enumerate(svc):
    r,c=divmod(i,5); box(0.45+c*1.88,5.15-r*1.35,1.68,0.95,t,fs=9.5)
arrow(5,7.05,5,6.7)
# data
layer(0.2,0.2,9.6,2.85,'#FFF6E5','#C9A24A','3. DATA LAYER')
from matplotlib.patches import Ellipse, Rectangle
def cyl(x,y,t):
    w,h=1.35,0.95
    ax.add_patch(Rectangle((x,y),w,h,fc='white',ec='none'))
    ax.plot([x,x],[y,y+h],c='#333',lw=1); ax.plot([x+w,x+w],[y,y+h],c='#333',lw=1)
    ax.add_patch(Ellipse((x+w/2,y),w,0.3,fc='white',ec='#333',lw=1))
    ax.add_patch(Ellipse((x+w/2,y+h),w,0.3,fc='white',ec='#333',lw=1))
    ax.text(x+w/2,y+h/2-0.05,t,ha='center',va='center',fontsize=9.5)
for i,t in enumerate(['Users','Vehicles','Rides','Transactions','Ratings','Live location\ncache']):
    cyl(0.5+i*1.55,1.05,t)
ax.text(5,0.45,'Relational database for records  +  fast in-memory cache for live driver locations',ha='center',fontsize=9,style='italic',color='#555')
arrow(5,3.55,5,3.05,'read / write data')
# external
layer(10.3,3.55,2.5,5.9,'#FFFFFF','#999999','External services',ls='--')
for i,t in enumerate(['Maps Service\n(routes, ETA)','Payment\nGateway','Push / SMS\nProvider']):
    box(10.55,7.4-i*1.55,2.0,0.95,t,fc='#FFF3D6')
arrow(9.8,5.6,10.3,5.6,'',ls='--')
ax.text(10.05,5.85,'API\ncalls',fontsize=8.5,ha='center')
plt.savefig('arch.png',dpi=200,bbox_inches='tight',facecolor='white')
