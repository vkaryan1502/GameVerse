import unreal,json,time,traceback,os
ROOT='C:/Users/vk285/Documents/New folder/'
queue_state={'last':None,'next':0}
def run_editor_queue(dt):
 if time.monotonic()<queue_state['next']:return
 queue_state['next']=time.monotonic()+2
 try:
  job=json.load(open(ROOT+'editor-queue-job.json'))
  if job['id']==queue_state['last']:return
  queue_state['last']=job['id']
  if job.get('stop'):
   unreal.unregister_slate_post_tick_callback(editor_queue_handle);return
  path=os.path.abspath(ROOT+job['script'])
  if os.path.dirname(path)!=os.path.abspath(ROOT):raise ValueError('Outside workspace')
  exec(compile(open(path).read(),path,'exec'),{'__name__':'__main__'})
  result={'id':job['id'],'completed':True}
 except Exception:result={'id':queue_state['last'],'error':traceback.format_exc()}
 open(ROOT+'editor-queue-result.json','w').write(json.dumps(result,indent=2))
editor_queue_handle=unreal.register_slate_post_tick_callback(run_editor_queue)
