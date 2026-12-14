import json,sys,base64,urllib.request,subprocess,time
f,a,b=sys.argv[1],sys.argv[2],sys.argv[3]
subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",a,"-to",b,"-i",f,"-ac","1","-ar","16000","/tmp/_o.mp3"],check=True)
body={"contents":[{"parts":[{"inlineData":{"mimeType":"audio/mp3","data":base64.b64encode(open("/tmp/_o.mp3","rb").read()).decode()}},{"text":"Transcribe exactly what is said. Only the words."}]}],"generationConfig":{"temperature":0}}
for m in ["gemini-3.5-flash-lite","gemini-3.6-flash","gemini-3.5-flash"]*3:
    try:
        r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
        print(json.load(urllib.request.urlopen(r,timeout=120))["candidates"][0]["content"]["parts"][0]["text"].strip()); break
    except Exception as e: time.sleep(4)
