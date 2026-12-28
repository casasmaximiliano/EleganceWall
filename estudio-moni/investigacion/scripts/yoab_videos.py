"""Videos de You Open a Business con vistas en vivo (YouTube Data API; la clave la inyecta el proxy). Uso: python3 yoab_videos.py"""
import json,urllib.request,urllib.parse,re
A="https://www.googleapis.com/youtube/v3/"
get=lambda ep,**p: json.load(urllib.request.urlopen(A+ep+"?"+urllib.parse.urlencode(p),timeout=60))
v=None; ch="UCKDx1PMvwiD-Lg1mU8NAOxQ"
c=get("channels",part="statistics,contentDetails,snippet",id=ch)["items"][0]
print(c["snippet"]["title"],ch,c["statistics"])
ids=[i["contentDetails"]["videoId"] for i in get("playlistItems",part="contentDetails",playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"],maxResults=50)["items"]]
for x in get("videos",part="snippet,statistics,contentDetails,status",id=",".join(ids))["items"]:
    s=x["statistics"]; print(x["snippet"]["publishedAt"][5:16],x["id"],x["contentDetails"]["duration"],"v",s.get("viewCount"),"l",s.get("likeCount"),"c",s.get("commentCount"),x["snippet"]["title"])
