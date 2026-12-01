from common import *

def render_input(value):
 if isinstance(value,list):return [render_input(x) for x in value]
 if isinstance(value,dict):
  if value.get('type')=='local_image':
   path=OUT/value['path'];assert sha(path)==value['sha256']
   return {'type':'input_image','image_url':'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode(),'detail':'high'}
  return {k:render_input(v) for k,v in value.items()}
 return value

def explicit_history(messages):
 # Preserve visible tool history while omitting provider-bound opaque items.
 result=[]
 for item in messages:
  if item.get('type')=='reasoning':continue
  item=dict(item)
  if item.get('type')=='function_call':item={k:item[k] for k in ['type','call_id','name','arguments']}
  elif item.get('type')=='message':
   item.pop('id',None);item.pop('status',None)
  result.append(item)
 return result

def _api_once(job,instructions,messages,tool_defs,tool_choice,max_tokens=32768):
 endpoint=os.environ['JUDGE_BASE_URL'].rstrip('/')
 assert endpoint.startswith('https://'),'Use an HTTPS Responses endpoint'
 token=os.environ['JUDGE_API_KEY'];assert token and '\n' not in token
 assert MODEL,'Set JUDGE_MODEL'
 messages=explicit_history(messages)
 signature={'model':MODEL,'reasoning_effort':EFFORT,'instructions':instructions,'input':messages,'tools':tool_defs,'tool_choice':tool_choice,'max_output_tokens':max_tokens}
 path=OUT/f'session_requests/{job}.json';rp=OUT/f'session_responses/{job}.json'
 if rp.exists() and read(rp).get('status')=='completed':
  prior=read(path);prior['input']=explicit_history(prior['input'])
  assert prior==signature,'Cached session inputs changed';return read(rp)
 assert not (OUT/'STOP_REQUESTS').exists(),'Evaluation paused'
 if rp.exists():
  archive=OUT/f'session_attempts/{job}_{time.time_ns()}';archive.mkdir(parents=True,exist_ok=True)
  for old in [path,rp,rp.with_suffix('.sse')]:
   if old.exists():shutil.copy2(old,archive/old.name)
 dump(path,signature)
 body={'model':MODEL,'instructions':instructions,'input':render_input(messages),'tools':tool_defs,'tool_choice':tool_choice,'parallel_tool_calls':False,'reasoning':{'effort':EFFORT},'max_output_tokens':max_tokens,'store':False,'stream':True,'include':['reasoning.encrypted_content']}
 started=time.time()
 temp_root=OUT/'tmp';temp_root.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=temp_root,prefix='session-') as td:
  td=Path(td);q=td/'request.json';q.write_text(json.dumps(body,ensure_ascii=False));conf=td/'curl.conf';sp=OUT/f'session_responses/{job}.sse';sp.parent.mkdir(parents=True,exist_ok=True)
  conf.write_text('url = '+json.dumps(endpoint+'/responses')+'\nheader = '+json.dumps('Authorization: Bearer '+token)+'\nheader = "Content-Type: application/json"\ndata-binary = '+json.dumps('@'+str(q))+'\noutput = '+json.dumps(str(sp))+'\nconnect-timeout = 20\nmax-time = 1200\nwrite-out = "%{http_code}"\n');conf.chmod(0o600)
  proc=subprocess.run([shutil.which('curl') or 'curl','-N','-sS','--config',str(conf)],capture_output=True,text=True)
  raw=sp.read_bytes() if sp.exists() else b'';raw=raw.replace(token.encode(),b'[REDACTED]');sp.write_bytes(raw)
  response={}
  for line in raw.decode(errors='replace').splitlines():
   if not line.startswith('data:'):continue
   try:x=json.loads(line[5:].strip())
   except ValueError:continue
   if x.get('type') in ['response.completed','response.incomplete','response.failed']:response=x.get('response',{})
   elif x.get('type')=='error':response={'status':'error','error':x}
  if not response:
   try:response=json.loads(raw)
   except ValueError:response={'status':'error','error':'No terminal response'}
  response['_run']={'job':job,'http':proc.stdout[-3:],'elapsed_s':round(time.time()-started,2),'requested_model':MODEL,'effort':EFFORT,'conversation_transport':'explicit function history; opaque provider reasoning omitted'}
  dump(rp,response);print('API',job,response.get('status'),response['_run']['elapsed_s'],flush=True)
  assert response.get('status')=='completed',(job,response.get('error') or response.get('incomplete_details'))
  assert response['model']==MODEL
  return response

def api(job,instructions,messages,tool_defs,tool_choice,max_tokens=32768):
 for attempt in range(3):
  try:return _api_once(job,instructions,messages,tool_defs,tool_choice,max_tokens)
  except AssertionError as e:
   transient=any(x in str(e).lower() for x in ['service_unavailable','overloaded','rate_limit','no terminal response','429','502','503','504','connection refused','failed to connect','connection reset','请稍后重试'])
   if not transient or attempt==2:raise
   print('TRANSIENT_RETRY',job,attempt+1,flush=True);time.sleep(3*(attempt+1))
