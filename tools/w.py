import json,re,pandas as pd,numpy as np
pd.set_option('display.width',200,'display.max_colwidth',70,'display.max_rows',200)
raw=open('/tmp/claude-tool-results/80fd63e7-d3ba-5de9-b191-c29765c13582/mcp-task-result-jtainwpfaaec-9bbf92d0.txt').read()
j=json.loads(raw[raw.index('{'):raw.rindex('}')+1]); d=pd.DataFrame(j['data']); print({k:v for k,v in j.items() if k!='data'}, len(d))
d['pub']=pd.to_datetime(d.published_at); d=d[d.pub>='2026-11-28'].copy()
d['sec']=d.video_length.map(lambda s:sum(int(x)*60**i for i,x in enumerate(reversed(s.split(':')))))
d['stay']=d.engaged_views/d.views*100; d['like1k']=d.likes/d.views*1000
d['t']=d.video_title.str.replace(r'#\S+','',regex=True).str.strip()
d['w']=d.pub.dt.strftime('%m-%d')
print(d.groupby('account_name').agg(n=('views','size'),sum=('views','sum'),med=('views','median'),top5=('views',lambda x:x.nlargest(5).sum()/x.sum())))
x=d.sort_values('views',ascending=False)
print(x[['account_name','w','sec','views','stay','average_view_percentage','like1k','shares','t']].head(28).round(0).to_string(index=False))
q=d[(d.views>=400)]
print(len(q),'spearman'); 
for c in ['stay','average_view_percentage','sec','like1k']: print(c, q.groupby('account_name').apply(lambda g:round(g.views.corr(g[c],method='spearman'),2)).to_dict(), round(q.views.corr(q[c],method='spearman'),2))
print(q.groupby(pd.cut(q.sec,[0,9,13,17,25,99])).views.agg(['size','median','mean','max']).round(0))
print(q.groupby(pd.cut(q.average_view_percentage,[0,70,85,100,115,400])).views.agg(['size','median','mean','max']).round(0))
print(q.groupby(pd.cut(q.stay,[0,45,50,55,60,100])).views.agg(['size','median','max']).round(0))
print('>=10K:',(d.views>=10000).sum(),'von',len(d),'| >=5K',(d.views>=5000).sum())
