"""Figures for Theory 3 (fictional city, made-up data).

Usage: python3 theory3_figures.py <output folder>
"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Rectangle
import sys
OUT=sys.argv[1]
rng=np.random.default_rng(7)
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11})
SEQ=["#fef0d9","#fdcc8a","#fc8d59","#d7301f"]  # colorbrewer OrRd4
GRP=["#1b9e77","#7570b3"]
def save(fig,name):
    fig.savefig(f"{OUT}/{name}",dpi=150,bbox_inches="tight",facecolor="white"); plt.close(fig)
def grid(ax,vals,cmap,norm,title):
    ax.imshow(vals,cmap=cmap,norm=norm,origin="upper")
    n,m=vals.shape
    for i in range(n+1): ax.axhline(i-.5,color="white",lw=1)
    for j in range(m+1): ax.axvline(j-.5,color="white",lw=1)
    ax.set_xticks([]);ax.set_yticks([]);ax.set_title(title,fontsize=12,fontweight="bold")
    for s in ax.spines.values(): s.set_visible(False)

# synthetic city: centre + east side poorer
N=12
yy,xx=np.mgrid[0:N,0:N]
low_inc=np.clip(10+35*np.exp(-((xx-9)**2+(yy-8)**2)/14)+rng.normal(0,4,(N,N)),2,60)
cm4=ListedColormap(SEQ)

# A: socio-spatial differentiation
edu=np.clip(low_inc*0.8+rng.normal(0,5,(N,N)),2,60)
park=np.clip(20+30*np.exp(-((xx-2)**2+(yy-3)**2)/18)+rng.normal(0,3,(N,N)),0,60)
fig,axs=plt.subplots(1,3,figsize=(12,4.4))
for ax,v,t in zip(axs,[low_inc,edu,park],["Share of low-income residents","Share with only basic education","Green space within walking distance"]):
    q=np.quantile(v,[0,.25,.5,.75,1]); grid(ax,v,cm4,BoundaryNorm(q,4),t)
fig.text(.5,.02,"Lightest = lowest quarter of areas, darkest = highest quarter. Fictional city, made-up data.",ha="center",fontsize=10,color="#444")
fig.suptitle("The same city differs from area to area in many ways at once",fontsize=14,fontweight="bold",y=1.0)
save(fig,"3_Theory_socio-spatial_differentiation.png")

# B: segregation
n=10
mixed=rng.permutation(np.r_[np.zeros(50),np.ones(50)]).reshape(n,n)
seg=np.zeros((n,n)); seg[:, :5]=0; seg[:,5:]=1
# swap a few households across the border, same number each way, so both cities have 50/50
a=rng.choice(np.flatnonzero(seg.ravel()==0),4,replace=False); b=rng.choice(np.flatnonzero(seg.ravel()==1),4,replace=False)
seg.flat[a]=1; seg.flat[b]=0
fig,axs=plt.subplots(1,2,figsize=(9,4.8))
gcm=ListedColormap(GRP)
for ax,v,t in zip(axs,[mixed,seg],["Mixed city","Segregated city"]):
    grid(ax,v,gcm,BoundaryNorm([-.5,.5,1.5],2),t)
    ax.text(4.5,10.2,f"Group A: {int((v==0).sum())}%   Group B: {int((v==1).sum())}%",ha="center",va="top",fontsize=10)
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=GRP[0],label="Household of group A"),Patch(color=GRP[1],label="Household of group B")],loc="lower center",ncol=2,frameon=False,bbox_to_anchor=(.5,-.04))
fig.suptitle("Same population, different spatial pattern",fontsize=14,fontweight="bold")
save(fig,"3_Theory_spatial_segregation.png")

# C: step by step pattern -> impact
svc=[(2,2),(3,9),(10,2)]  # (row,col) health centres
dist=np.min([np.hypot(yy-r,xx-c) for r,c in svc],axis=0)*0.25  # km, 250 m cells
fig,axs=plt.subplots(1,3,figsize=(13,4.8))
q=np.quantile(low_inc,[0,.25,.5,.75,1])
grid(axs[0],low_inc,cm4,BoundaryNorm(q,4),"1. Map the pattern")
axs[0].set_xlabel("Share of low-income residents\n(darker = higher)",fontsize=10)
grid(axs[1],dist,ListedColormap(["#f7fcf5","#c7e9c0","#74c476","#238b45"][::-1]),BoundaryNorm([0,.5,1,1.5,3],4),"2. Add another layer")
for r,c in svc: axs[1].plot(c,r,marker="P",ms=13,color="#08306b",mec="white")
axs[1].set_xlabel("Distance to nearest health centre (+)\n(lighter = further away)",fontsize=10)
hot=(low_inc>=q[3])&(dist>1.0)
show=np.where(hot,2,np.where(low_inc>=q[3],1,0))
grid(axs[2],show,ListedColormap(["#eeeeee","#fdae61","#b2182b"]),BoundaryNorm([-.5,.5,1.5,2.5],3),"3. Combine to find the impact")
axs[2].set_xlabel("Red = many low-income residents AND\n> 1 km to a health centre",fontsize=10)
for ax in axs: ax.xaxis.set_label_position("bottom")
fig.suptitle("From a socio-spatial pattern to its possible impact (fictional city, made-up data)",fontsize=13,fontweight="bold")
save(fig,"3_Theory_pattern_to_impact.png")

# D: monitoring policy
target=(slice(6,11),slice(6,12))
t1=low_inc.copy(); t2=low_inc.copy(); t2[target]-=rng.uniform(5,12,t2[target].shape); t2=np.clip(t2,2,60)
fig=plt.figure(figsize=(14,5)); gs=fig.add_gridspec(1,3,width_ratios=[1,1,1.3],wspace=0.35)
axs=[fig.add_subplot(gs[0]),fig.add_subplot(gs[1]),fig.add_subplot(gs[2])]
for ax,v,t in zip(axs[:2],[t1,t2],["Year 0: before the programme","Year 10: after the programme"]):
    grid(ax,v,cm4,BoundaryNorm(q,4),t)
    ax.add_patch(Rectangle((5.5,5.5),6,5,fill=False,ec="#08306b",lw=3,ls="--"))
yrs=np.arange(0,11)
tgt=t1[target].mean()+(t2[target].mean()-t1[target].mean())*np.clip((yrs-2)/7,0,1)+rng.normal(0,.6,11)
city=np.full(11,low_inc.mean())+rng.normal(0,.5,11)
ax=axs[2]; ax.plot(yrs,tgt,"-o",color="#d7301f",label="Programme area (dashed box)"); ax.plot(yrs,city,"-o",color="#777",label="Whole city")
ax.axvspan(2,9,color="#08306b",alpha=.08); ax.set_ylim(0,max(tgt)+6); ax.text(5.5,max(tgt)+3,"programme running",ha="center",fontsize=9,color="#08306b")
ax.set_xlabel("Year"); ax.set_ylabel("Share of low-income residents (%)"); ax.legend(frameon=False,fontsize=9,loc="lower right"); ax.set_title("Compare over time",fontsize=12,fontweight="bold")
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.suptitle("Monitoring a policy: map the same indicator before and after (fictional data)",fontsize=13,fontweight="bold",y=1.02)
save(fig,"3_Theory_policy_monitoring.png")

# E: raster vs vector grid
vals=np.array([[12,15,-1,8],[20,31,26,-1],[18,40,35,22],[9,14,27,30]])
fig,axs=plt.subplots(1,2,figsize=(12,5),gridspec_kw={"width_ratios":[1,1.5]})
ax=axs[0]; cm=ListedColormap(["#bdbdbd"]+SEQ); norm=BoundaryNorm([-1.5,0,13,20,28,45],5)
grid(ax,vals,cm,norm,"Raster: one value per cell")
for i in range(4):
    for j in range(4): ax.text(j,i,vals[i,j],ha="center",va="center",fontsize=12)
ax.set_xlabel("An image of pixels. Each pixel stores one number,\nand its colour shows that number.",fontsize=10)
ax=axs[1]; ax.set_xlim(0,10.3); ax.set_ylim(0,6.2); ax.axis("off"); ax.set_title("Vector grid: each cell is a polygon with a row of attributes",fontsize=12,fontweight="bold")
ids=[[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
for i in range(4):
    for j in range(4):
        ax.add_patch(Rectangle((j*0.95+.1,5.2-(i+1)*0.95-.3+0.95),0.9,0.9,fc="#e8e4f2",ec="#5b4b8a",lw=1.5))
        ax.text(j*0.95+.55,5.2-i*0.95-.3+0.95-0.5,ids[i][j],ha="center",va="center",fontsize=9,color="#5b4b8a")
rows=[("id","ko_ika18y","ko_perus","hr_pi_tul"),("1","148","12","20"),("2","95","15","14"),("3","6","-1","-1"),("6","410","31","52"),("…","…","…","…")]
for r,row in enumerate(rows):
    for c,txt in enumerate(row):
        x=4.1+c*1.5; y=5.2-r*0.62
        ax.add_patch(Rectangle((x,y-0.3),1.5,0.6,fc="#5b4b8a" if r==0 else ("#f0f0f0" if txt=="-1" or row[0]=="3" else "white"),ec="#999"))
        ax.text(x+.75,y,txt,ha="center",va="center",fontsize=9 if r==0 else 10,color="white" if r==0 else "black",fontweight="bold" if r==0 else None)
ax.text(4.1,1.35,"Attribute table: many fields per cell.\n-1 = value hidden for privacy (cell 3 has fewer than 10 adults).",fontsize=10,va="top")
save(fig,"3_Theory_raster_vs_vector_grid.png")

# F: classification (the six modes of QGIS Graduated symbology)
# skewed, spatially structured values: a few high-value hotspots, most cells low
vals=np.clip(4+30*np.exp(-((xx-8)**2+(yy-7)**2)/10)+18*np.exp(-((xx-2)**2+(yy-10)**2)/4)+rng.lognormal(1.3,0.6,(N,N)),2,80)
v=vals.ravel(); k=4
def jenks(data,k):
    d=np.sort(data); n=len(d)
    import itertools
    best=None
    # simple DP
    mat1=np.zeros((n+1,k+1)); mat2=np.full((n+1,k+1),np.inf)
    mat1[1,1:]=1; mat2[1,1:]=0
    for l in range(2,n+1):
        s1=s2=w=0
        for m in range(1,l+1):
            i3=l-m+1; val=d[i3-1]; s2+=val*val; s1+=val; w+=1; var=s2-s1*s1/w
            if i3>1:
                for j in range(2,k+1):
                    if mat2[l,j]>=var+mat2[i3-1,j-1]: mat1[l,j]=i3; mat2[l,j]=var+mat2[i3-1,j-1]
        mat1[l,1]=1; mat2[l,1]=var
    br=[d[-1]]; kk=n
    for j in range(k,1,-1):
        idx=int(mat1[kk,j])-2; br.append(d[idx]); kk=int(mat1[kk,j])-1
    return [d[0]]+sorted(br)
mu,sd=v.mean(),v.std()
lo,hi=v.min(),v.max()
methods={
 "Equal Count (Quantile)":np.quantile(v,np.linspace(0,1,k+1)),
 "Equal Interval":np.linspace(lo,hi,k+1),
 "Logarithmic Scale":np.exp(np.linspace(np.log(lo),np.log(hi),k+1)),
 "Natural Breaks (Jenks)":np.array(jenks(v,k)),
 "Pretty Breaks":np.array([lo,10,20,30,hi]),
 "Standard Deviation":np.clip(np.array([lo,mu-0.5*sd,mu+0.5*sd,mu+1.5*sd,hi]),lo,hi),
}
fig,axs=plt.subplots(4,3,figsize=(13,15.5),gridspec_kw={"height_ratios":[1.5,0.8,1.5,0.8],"hspace":0.55})
bins=np.linspace(0,hi,30)
for n,(name,br) in enumerate(methods.items()):
    r,c=2*(n//3),n%3
    br=np.array(br,float); br[0]=lo-1e-6; br[-1]=hi+1e-6; br=np.maximum.accumulate(br)
    grid(axs[r,c],vals,cm4,BoundaryNorm(br,4),name)
    ax=axs[r+1,c]; cls=np.digitize(v,br[1:-1]); counts=np.bincount(cls,minlength=4)
    ax.hist(v,bins=bins,color="#999999",zorder=2)
    for b in br[1:-1]: ax.axvline(b,color="#333",lw=1.5,ls="--",zorder=3)
    for q_ in range(4): ax.axvspan(max(br[q_],0),br[q_+1],color=SEQ[q_],alpha=.6,lw=0,zorder=1)
    ax.set_title("Cells per class: "+" / ".join(map(str,counts)),fontsize=10)
    ax.set_xlabel("Value (e.g. % low-income)",fontsize=9)
    if c==0: ax.set_ylabel("Number of cells",fontsize=9)
    for sp in ["top","right"]: ax.spines[sp].set_visible(False)
fig.suptitle("The same data in four classes, with the six classification modes of QGIS",fontsize=14,fontweight="bold",y=0.93)
fig.text(.5,.07,"Maps: a fictional city (made-up data). Histograms: how many cells have each value; dashed lines are the class breaks, colours match the map.",ha="center",fontsize=10,color="#444")
save(fig,"3_Theory_classification_methods_compared.png")
print("done")
