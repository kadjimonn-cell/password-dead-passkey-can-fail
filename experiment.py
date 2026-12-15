import json,pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import *
df=pd.read_csv('https://raw.githubusercontent.com/GregaVrbancic/Phishing-Dataset/master/dataset_full.csv')
y=df['phishing'].astype(int); X=df.drop(columns=['phishing']).fillna(-1)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
def m(model,X,y):
 p=model.predict(X); s=model.predict_proba(X)[:,1]
 return dict(accuracy=float(accuracy_score(y,p)),precision=float(precision_score(y,p)),recall=float(recall_score(y,p)),f1=float(f1_score(y,p)),roc_auc=float(roc_auc_score(y,s)),average_precision=float(average_precision_score(y,s)),caught=int(((p==1)&(y.values==1)).sum()),phishing_total=int(y.sum()))
res=dict(dataset_total=len(df),phishing=int(y.sum()),legitimate=int((1-y).sum()),train=len(Xtr),test=len(Xte),features=X.shape[1])
for name,model in [('logistic',make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000))),('gaussian_nb',GaussianNB())]:
 model.fit(Xtr,ytr); res[name+'_clean']=m(model,Xte,yte)
 # trusted login disguise: set tls, spf, google index true for phishing
 Xf=Xte.copy(); mask=yte.values==1
 for c in ['tls_ssl_certificate','domain_spf','url_google_index','domain_google_index']:
  Xf.loc[mask,c]=1
 res[name+'_trusted_disguise']=m(model,Xf,yte)
print(json.dumps(res,indent=2)); open('/home/hatch/workspace/research_paper_14_passkey/results.json','w').write(json.dumps(res,indent=2))
