import json,sys,statistics as st
for c in sys.argv[1:]:
    d=json.load(open(f'datos_{c}.json')); v=sorted(d['v'],key=lambda x:x['f']); vv=[x['v'] for x in v]
    print('\n##',d['canal'],d['creado'][:10],'subs',d['st'].get('subscriberCount'),'videos',len(v),'mediana',int(st.median(vv)),'top1 %d%%'%(100*max(vv)/max(1,sum(vv))),'dur med %d s'%st.median([x['d'] for x in v]))
    for x in (v if len(v)<=24 else v[:9]+v[-9:]): print('  ',x['f'][5:10],f"{x['d']//60}:{x['d']%60:02d}",x['v'],x['l'],x['t'][:88])
