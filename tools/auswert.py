# auswert.py <Windsor-Ergebnisdatei youtube> [ab JJJJ-MM-TT] : Tabelle je Clip + 48-h-Urteil. Felder: account_name video video_title published_at video_length privacy_status video_view_count (letzte 30 Tage; Trial liefert nicht mehr)
import sys,json,pandas as pd
s=open(sys.argv[1]).read(); d=pd.DataFrame(json.loads(s[s.index('{'):s.rindex('}')+1])['data']); ab=sys.argv[2] if len(sys.argv)>2 else '2026-12-30'
d['pub']=pd.to_datetime(d.published_at,utc=True); d=d[(d['pub']>=ab)&(d.privacy_status=='public')].sort_values('video_view_count',ascending=False)
d['h']=((pd.Timestamp.now(tz='UTC')-d['pub']).dt.total_seconds()/3600).round(0)
d['urteil']=[('TREFFER' if v>=9000 else 'ok' if v>=4000 else 'FLOP') if h>=48 else ('laeuft gut' if v>=4000 else 'offen') for v,h in zip(d.video_view_count,d.h)]
print(d[['account_name','h','video_view_count','urteil','video_title']].to_string(index=False)); print(d.groupby('account_name').video_view_count.agg(['size','median','sum']))
