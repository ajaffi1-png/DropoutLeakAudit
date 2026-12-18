# REVIEWER analyses on saved FULL/remedial tables only (no retraining). Writes to reviewer/.
import pandas as pd, numpy as np, scipy.stats as st
import os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')
T = os.path.join(BASE, 'main') + '/'; R = os.path.join(BASE, 'remedial') + '/'; O = os.path.join(BASE, 'reviewer') + '/'
pf=pd.read_csv(T+'per_fold_seed_metrics.csv')
rows=[]
for (d,m),sub in pf.groupby(['dataset','model']):
    if m=='Majority': continue
    for pr in ['P1','P3','P4','P5']:
        for met in ['bal_acc','auc']:
            a=sub[sub.protocol==pr].sort_values(['seed','fold']); b=sub[sub.protocol=='P0'].sort_values(['seed','fold'])
            if len(a)!=len(b) or len(a)==0: continue
            diff=a[met].values-b[met].values; J=len(diff)
            n_te=b.n_test.mean(); n_tr=n_te*4
            var=np.var(diff,ddof=1); corr=(1/J+n_te/n_tr)
            t=diff.mean()/np.sqrt(corr*var) if var>0 else np.nan
            p=2*st.t.sf(abs(t),J-1) if var>0 else np.nan
            rows.append(dict(dataset=d,model=m,protocol=pr,metric=met,n_pairs=J,gap_mean=diff.mean(),t_corrected=t,p_corrected=p))
df=pd.DataFrame(rows)
for met in df.metric.unique():
    msk=(df.metric==met)&df.p_corrected.notna(); ps=df.loc[msk,'p_corrected'].values; o=np.argsort(ps); mm=len(ps); adj=np.empty(mm); run=0
    for k,j in enumerate(o): run=max(run,(mm-k)*ps[j]); adj[j]=min(1,run)
    df.loc[msk,'p_holm_corrected']=adj
df.round(6).to_csv(O+'RV1_corrected_resampled_ttest.csv',index=False)
# RV2 decision endpoints normalised: lift and share of maximum attainable precision at 20% capacity
r6=pd.read_csv(R+'R6_domain_endpoint_summary.csv')
r6['lift_at20']=r6.alert_precision_at20_mean/r6.base_rate_mean
r6['max_precision_at20']=np.minimum(1.0,r6.base_rate_mean/0.20)
r6['share_of_max_at20']=r6.alert_precision_at20_mean/r6.max_precision_at20
r6[['dataset','protocol','model','base_rate_mean','alert_precision_at20_mean','lift_at20','max_precision_at20','share_of_max_at20','alert_recall_at20_mean']].round(4).to_csv(O+'RV2_alert_normalised.csv',index=False)
print(df[(df.protocol=='P1')&(df.metric=='bal_acc')].round(4).to_string())
print(r6[['dataset','protocol','model','lift_at20','share_of_max_at20','alert_recall_at20_mean']].round(3).to_string())
