# Generates 4_Theory_buffer_types.png and 4_Theory_buffer_and_overlay.png (made-up data).
# Usage: python 4_Theory_figures.py <output folder>   (needs matplotlib, shapely)
import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import Point, LineString, Polygon
from shapely.ops import unary_union
OUT=sys.argv[1]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11})
FEAT="#5b4b8a"; BUF="#9ecae1"; BUFE="#3182bd"
def poly(ax,g,**kw):
    gs=getattr(g,"geoms",[g])
    for p in gs:
        x,y=p.exterior.xy; ax.fill(x,y,**kw)
        for h in p.interiors:
            x,y=h.xy; ax.fill(x,y,color="white")
def clean(ax,t):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t,fontsize=12,fontweight="bold")
def save(fig,n): fig.savefig(f"{OUT}/{n}",dpi=150,bbox_inches="tight",facecolor="white"); plt.close(fig)

# Figure 1: buffer around point / line / polygon, and dissolve
pts=[Point(0,0),Point(1.3,0.6),Point(0.4,1.6)]
line=LineString([(0,0),(1,1.2),(2.2,0.8),(3,1.8)])
pg=Polygon([(0,0),(1.6,0.2),(2,1.4),(0.8,2),(0.1,1.2)])
fig,axs=plt.subplots(1,4,figsize=(15,4.2))
ax=axs[0]
for p in pts: poly(ax,p.buffer(0.7),fc=BUF,ec=BUFE,alpha=.55,lw=1.5)
for p in pts: ax.plot(p.x,p.y,"o",color=FEAT,ms=8)
clean(ax,"Points")
ax=axs[1]; poly(ax,line.buffer(0.45),fc=BUF,ec=BUFE,alpha=.7,lw=1.5); x,y=line.xy; ax.plot(x,y,color=FEAT,lw=3); clean(ax,"Line")
ax=axs[2]; poly(ax,pg.buffer(0.45),fc=BUF,ec=BUFE,alpha=.7,lw=1.5); poly(ax,pg,fc=FEAT,alpha=.9); clean(ax,"Polygon")
ax=axs[3]; poly(ax,unary_union([p.buffer(0.7) for p in pts]),fc=BUF,ec=BUFE,alpha=.7,lw=1.5)
for p in pts: ax.plot(p.x,p.y,"o",color=FEAT,ms=8)
clean(ax,"Points, dissolved")
fig.text(.5,.0,"Purple = input features, blue = buffer at a fixed distance. Without dissolving (left), each point gets its own, overlapping buffer.\nWith dissolve (right), overlapping buffers are merged into one area.",ha="center",fontsize=10,color="#333")
save(fig,"4_Theory_buffer_types.png")

# Figure 2: buffer + overlay = schools near busy road
rng=np.random.default_rng(3)
road=LineString([(0,3.2),(3,2.6),(5.5,3.6),(9,3.0)])
schools=[Point(1,4.2),Point(2.4,2.2),Point(4.2,3.9),Point(6.2,5.4),Point(7.4,2.1),Point(8.3,4.9),Point(3.6,0.7),Point(5.8,3.0)]
buf=road.buffer(1.0)
fig,axs=plt.subplots(1,3,figsize=(15,4.4))
for i,ax in enumerate(axs):
    if i>=1: poly(ax,buf,fc=BUF,ec=BUFE,alpha=.6,lw=1.5)
    x,y=road.xy; ax.plot(x,y,color="#636363",lw=5,solid_capstyle="round")
    for s in schools:
        inside=buf.intersects(s)
        col="#d7301f" if (i==2 and inside) else ("#bdbdbd" if i==2 else "#fdae61")
        ax.plot(s.x,s.y,marker="s",ms=11,color=col,mec="black")
    ax.set_xlim(-0.5,9.5); ax.set_ylim(0,6); clean(ax,["1. Input layers","2. Buffer analysis","3. Overlay analysis"][i])
axs[0].set_xlabel("")
for ax,t in zip(axs,["A busy road (line) and schools (points)","Buffer: everything within 200 m of the road","Select by location: schools that intersect\nthe buffer (red) are within 200 m"]):
    ax.text(4.5,-0.3,t,ha="center",va="top",fontsize=10.5)
fig.suptitle("How many schools are within 200 m of a busy road? (fictional data)",fontsize=13,fontweight="bold")
save(fig,"4_Theory_buffer_and_overlay.png")
print("ok")
