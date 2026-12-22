"""leer.py ID…: datos públicos de los últimos 100 videos de cada canal → datos_ID.json"""
import sys,json,re,urllib.request,urllib.parse
B='https://www.googleapis.com/youtube/v3/'; S='/tmp/yt/'
def g(r,**k):
    return json.load(urllib.request.urlopen(B+r+'?'+urllib.parse.urlencode(k),timeout=40))
def seg(d):
    m=re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d); a=[int(x or 0) for x in m.groups()]; return a[0]*86400+a[1]*3600+a[2]*60+a[3]
if __name__=='__main__':
  for c in sys.argv[1:]:
    ch=g('channels',part='snippet,statistics,contentDetails,status',id=c)['items'][0]; up=ch['contentDetails']['relatedPlaylists']['uploads']
    ids=[];t=None
    for _ in range(2):
        k=dict(part='contentDetails',playlistId=up,maxResults=50); 
        if t:k['pageToken']=t
        r=g('playlistItems',**k); ids+=[x['contentDetails']['videoId'] for x in r['items']]; t=r.get('nextPageToken')
        if not t:break
    vs=[]
    for i in range(0,len(ids),50): vs+=g('videos',part='snippet,statistics,contentDetails,status',id=','.join(ids[i:i+50]))['items']
    out=[dict(id=v['id'],t=v['snippet']['title'],f=v['snippet']['publishedAt'],d=seg(v['contentDetails'].get('duration','PT0S')),v=int(v['statistics'].get('viewCount',0)),l=int(v['statistics'].get('likeCount',0)),cat=v['snippet']['categoryId'],lang=v['snippet'].get('defaultAudioLanguage'),dl=v['snippet'].get('defaultLanguage'),mfk=v['status'].get('madeForKids'),up=v['status'].get('uploadStatus'),pr=v['status'].get('privacyStatus'),tags=len(v['snippet'].get('tags',[]))) for v in vs]
    json.dump(dict(canal=ch['snippet']['title'],creado=ch['snippet']['publishedAt'],st=ch['statistics'],v=out),open(S+f'datos_{c}.json','w'),ensure_ascii=False)
    print(ch['snippet']['title'],ch['snippet']['publishedAt'][:10],ch['statistics'],len(out))
