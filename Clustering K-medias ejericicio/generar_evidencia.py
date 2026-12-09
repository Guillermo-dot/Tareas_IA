"""Reproduce localmente el ejercicio 7 (sin sustituir la evidencia de Colab)."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'evidencias'
OUT.mkdir(exist_ok=True)
ORIGINAL_CENTERS = np.array([[.2,2.3],[-1.5,2.3],[-2.8,1.8],[-2.8,2.8],[-2.8,1.3]])
ORIGINAL_STD = np.array([.4,.3,.1,.1,.1])
# Nubes separadas claramente; se mantienen n_samples, random_state y KMeans(random_state=42).
MODIFIED_CENTERS = np.array([[-6., 0.],[-3., 5.],[0., 0.],[3., 5.],[6., 0.]])
MODIFIED_STD = np.array([.45,.45,.45,.45,.45])

def experiment(label, centers, std):
    X, y = make_blobs(n_samples=2000, centers=centers, cluster_std=std, random_state=7)
    models = [KMeans(n_clusters=k, random_state=42).fit(X) for k in range(1,10)]
    inertias = [m.inertia_ for m in models]
    scores = [silhouette_score(X, m.labels_) for m in models[1:]]
    best_sil_k = int(np.argmax(scores) + 2)
    # Scatter
    fig, ax = plt.subplots(figsize=(7,5)); ax.scatter(X[:,0],X[:,1],c=y,cmap='tab10',s=8,alpha=.65)
    ax.scatter(centers[:,0],centers[:,1],c='black',marker='X',s=100,label='Centros generadores')
    ax.set(title=f'{label}: datos (n=2000)',xlabel='x₁',ylabel='x₂'); ax.legend(); fig.tight_layout()
    fig.savefig(OUT/f'{label.lower()}_scatter.png',dpi=150); plt.close(fig)
    # Voronoi via nearest fitted centers from k=5
    model=models[4]; xx,yy=np.meshgrid(np.linspace(X[:,0].min()-1,X[:,0].max()+1,350),np.linspace(X[:,1].min()-1,X[:,1].max()+1,350))
    labels=model.predict(np.c_[xx.ravel(),yy.ravel()]).reshape(xx.shape)
    fig,ax=plt.subplots(figsize=(7,5)); ax.contourf(xx,yy,labels,alpha=.2,cmap='tab10'); ax.scatter(X[:,0],X[:,1],c=y,cmap='tab10',s=7,alpha=.6); ax.scatter(model.cluster_centers_[:,0],model.cluster_centers_[:,1],c='black',marker='X',s=90)
    ax.set(title=f'{label}: Voronoi K-means (k=5)',xlabel='x₁',ylabel='x₂'); fig.tight_layout(); fig.savefig(OUT/f'{label.lower()}_voronoi_k5.png',dpi=150); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4)); ax.plot(range(1,10),inertias,'o-'); ax.set(xticks=range(1,10),xlabel='k',ylabel='Inercia',title=f'{label}: curva del codo'); ax.grid(alpha=.3); fig.tight_layout(); fig.savefig(OUT/f'{label.lower()}_codo.png',dpi=150); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4)); ax.plot(range(2,10),scores,'o-'); ax.axvline(best_sil_k,color='red',ls='--',label=f'Máximo k={best_sil_k}'); ax.set(xticks=range(2,10),xlabel='k',ylabel='Silueta media',title=f'{label}: silueta'); ax.grid(alpha=.3); ax.legend(); fig.tight_layout(); fig.savefig(OUT/f'{label.lower()}_silueta.png',dpi=150); plt.close(fig)
    return {'version':label,'centers':centers.tolist(),'std':std.tolist(),'inertia_k3':inertias[2],'inertia_k5':inertias[4],'inertia_k8':inertias[7],'silhouette_best_k':best_sil_k,'silhouette_best':max(scores),'silhouette_k4':scores[2],'silhouette_k5':scores[3]}

results=[experiment('Original',ORIGINAL_CENTERS,ORIGINAL_STD),experiment('Modificado',MODIFIED_CENTERS,MODIFIED_STD)]
with (OUT/'metricas.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
for r in results:
    print(r['version'], 'inertia k3/k5/k8=',*[f"{r['inertia_k'+str(k)]:.3f}" for k in (3,5,8)], 'silhouette best=',r['silhouette_best_k'],f"({r['silhouette_best']:.4f})",'sil k4/k5=',f"{r['silhouette_k4']:.4f}",f"{r['silhouette_k5']:.4f}")
