import json
from pathlib import Path
job=json.load(open('hud-drop-dialog-job.json'))
mp={'Fn|Text':'Widget|SetText(Text)','Fn|Font':'Appearance|SetFontSize','Fn|Content':'Widget|Panel|SetContent','Fn|BorderColor':'Appearance|SetBrushColor','Fn|ButtonColor':'Button|Appearance|SetBackgroundColor','Fn|Anchors':'Layout|CanvasSlot|SetAnchors','Fn|Alignment':'Layout|CanvasSlot|SetAlignment','Fn|IntText':'Utilities|Text|ToText(Integer)','Fn|Wrap':'Appearance|SetAutoWrapText','Fn|GridWidth':'ChildLayout|SetMinDesiredSlotWidth','Fn|GridHeight':'ChildLayout|SetMinDesiredSlotHeight'}
code='import json\nB="editor_toolset.toolsets.blueprint.BlueprintTools."\ndef c(n,a):return execute_tool(B+n,json.dumps(a)).get("returnValue")\ndef run():\n out={}\n'
for path,s in job['graphs'].items():
 if path.endswith(':BuildDropDialog') or path.endswith(':BuildInventoryUI'):continue
 for a,b in mp.items():s=s.replace(a,b)
 code+=' c("write_graph_dsl",'+repr({'graph':{'refPath':path},'code':s})+')\n out['+repr(path)+']="compiled"\n'
code+=' return out\n'
Path('apply-hud-dialog-native.py').write_text(code)
