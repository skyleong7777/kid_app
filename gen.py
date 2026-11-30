import asyncio,json,os,hashlib,edge_tts
from gtts import gTTS
job=json.load(open('job.json'));os.makedirs('out',exist_ok=True);log=[]
def name(v,r,t):return hashlib.md5(f'{v}|{r}|{t}'.encode()).hexdigest()[:12]+'.mp3'
async def edge(v,r,t,p):
    for a in range(4):
        try: await edge_tts.Communicate(t,v,rate=r).save(p);return True
        except Exception as e: err=str(e);await asyncio.sleep(2)
    log.append(['edge-fail',v,r,t,err[:120]]);return False
async def main():
    for v,r,t in job['tasks']:
        p='out/'+name(v,r,t)
        if os.path.exists(p): continue
        if v.startswith('gtts:'):
            try: gTTS(t,lang=v[5:],slow=(r=='slow')).save(p)
            except Exception as e: log.append(['gtts-fail',v,r,t,str(e)[:120]])
        else: await edge(v,r,t,p)
    json.dump({'id':job['id'],'log':log,'files':{name(v,r,t):[v,r,t] for v,r,t in job['tasks'] if os.path.exists('out/'+name(v,r,t))}},open('out/index.json','w'),ensure_ascii=False,indent=0)
asyncio.run(main())
