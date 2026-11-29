# Temporary voice job for Little Learning Garden (deleted afterwards). Cantonese: Microsoft Edge zh-HK-HiuGaaiNeural -10%;
# Mandarin: Google Translate voice (gTTS zh-CN). Throttled with retries because the batch is large.
import asyncio,json,os,hashlib,time,edge_tts
from gtts import gTTS
job=json.load(open('job.json'));os.makedirs('out',exist_ok=True);log=[]
def name(v,r,t):return hashlib.md5(f'{v}|{r}|{t}'.encode()).hexdigest()[:12]+'.mp3'
async def edge(v,r,t,p):
    err=''
    for a in range(6):
        try:
            await edge_tts.Communicate(t,v,rate=r).save(p)
            if os.path.getsize(p)>500:return True
        except Exception as e: err=str(e)
        await asyncio.sleep(3*(a+1))
    log.append(['edge-fail',v,r,t,err[:120]]);return False
def gt(v,r,t,p):
    err=''
    for a in range(8):
        try:
            gTTS(t,lang=v[5:],slow=(r=='slow')).save(p)
            if os.path.getsize(p)>500:return True
        except Exception as e: err=str(e)
        time.sleep(5*(a+1))
    log.append(['gtts-fail',v,r,t,err[:120]]);return False
async def main():
    for v,r,t in job['tasks']:
        p='out/'+name(v,r,t)
        if os.path.exists(p): continue
        if v.startswith('gtts:'): gt(v,r,t,p); time.sleep(0.6)
        else: await edge(v,r,t,p); await asyncio.sleep(0.2)
    json.dump({'id':job['id'],'log':log,'files':{name(v,r,t):[v,r,t] for v,r,t in job['tasks'] if os.path.exists('out/'+name(v,r,t))}},open('out/index.json','w'),ensure_ascii=False,indent=0)
asyncio.run(main())
