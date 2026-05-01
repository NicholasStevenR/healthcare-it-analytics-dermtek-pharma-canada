"""Dermtek Pharma Canada - Project 2: Hydrocortisone 1%/2.5% Cream - Mild-Moderate Inflammatory Skin/IGA Clearance | Seed 359"""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, os
rng=np.random.default_rng(359); n_pts=24; months=np.arange(1,n_pts+1)
BLUE="#1F4E79"; ORANGE="#E36C09"; TEAL="#00B0A8"; RED="#C00000"; LGREY="#F2F2F2"
xbar=84.2; scale=10
data_xmr=rng.normal(xbar,scale*0.45,n_pts); data_xmr=np.clip(data_xmr,xbar-scale*0.8,xbar+scale*0.8)
data_xmr[3]=114.2; data_xmr[12]=54.2; data_xmr[20]=114.8
mr=np.abs(np.diff(data_xmr)); mr_bar=np.mean(mr); ucl_xmr=xbar+3*(mr_bar/1.128); lcl_xmr=xbar-3*(mr_bar/1.128)
pbar=0.684; n=100
data_p=rng.normal(pbar,0.04,n_pts); data_p=np.clip(data_p,0.50,0.85)
data_p[4]=0.574; data_p[13]=0.784; data_p[21]=0.594
ucl_p=pbar+3*np.sqrt(pbar*(1-pbar)/n); lcl_p=max(0,pbar-3*np.sqrt(pbar*(1-pbar)/n))
fig,axes=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
ax1,ax2=axes
for ax in axes: ax.set_facecolor(LGREY)
ax1.plot(months,data_xmr,color=BLUE,marker='o',ms=4,lw=1.5)
ax1.axhline(xbar,color=TEAL,lw=1.5,ls='--',label=f'X-bar={xbar}')
ax1.axhline(ucl_xmr,color=ORANGE,lw=1.2,ls=':',label=f'UCL={ucl_xmr:.1f}')
ax1.axhline(lcl_xmr,color=ORANGE,lw=1.2,ls=':',label=f'LCL={lcl_xmr:.1f}')
ooc1=[i for i in range(n_pts) if data_xmr[i]>ucl_xmr or data_xmr[i]<lcl_xmr]
ax1.scatter([months[i] for i in ooc1],[data_xmr[i] for i in ooc1],color=RED,zorder=5,s=50)
ax1.set_title("XmR Chart: Hydrocortisone IGA Clearance Rate (%)", color=BLUE, fontsize=10, fontweight='bold')
ax1.set_xlabel("Month",color=BLUE); ax1.set_ylabel("IGA Clearance Rate (%)",color=BLUE)
ax1.tick_params(colors=BLUE); ax1.legend(fontsize=7)
ax2.plot(months,data_p,color=BLUE,marker='s',ms=4,lw=1.5)
ax2.axhline(pbar,color=TEAL,lw=1.5,ls='--',label=f'p-bar={pbar}')
ax2.axhline(ucl_p,color=ORANGE,lw=1.2,ls=':',label=f'UCL={ucl_p:.3f}')
ax2.axhline(lcl_p,color=ORANGE,lw=1.2,ls=':',label=f'LCL={lcl_p:.3f}')
ooc2=[i for i in range(n_pts) if data_p[i]>ucl_p or data_p[i]<lcl_p]
ax2.scatter([months[i] for i in ooc2],[data_p[i] for i in ooc2],color=RED,zorder=5,s=50)
ax2.set_title("p-Chart: Hydrocortisone Therapy Adherence Rate", color=BLUE, fontsize=10, fontweight='bold')
ax2.set_xlabel("Month",color=BLUE); ax2.set_ylabel("Proportion Adherent",color=BLUE)
ax2.tick_params(colors=BLUE); ax2.legend(fontsize=7)
plt.tight_layout()
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"chart_p2.png")
plt.savefig(out,dpi=150,bbox_inches='tight'); plt.close(); print(f"Saved: {out}")
