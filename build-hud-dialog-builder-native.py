import json,re
from pathlib import Path
ns={};exec(Path('build-hud-dialog-native.py').read_text(),ns)
s=ns['job']['graphs']['/Game/UI/WBP_Inventory.WBP_Inventory:BuildDropDialog']
handlers=re.findall(r'\(Button\|Event\|BindEventtoOnClicked :self (\w+) :Delegate \(Handler\|(\w+) :self self\)\)',s)
for name,handler in handlers:
 s=s.replace(f'(Button|Event|BindEventtoOnClicked :self {name} :Delegate (Handler|{handler} :self self))',f'(Variables|Default|SetQuantity{handler}Button {name})')
for a,b in ns['mp'].items():s=s.replace(a,b)
code='''import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'}
 g={'refPath':bp['refPath']+':BuildDropDialog'}
'''
for name,handler in handlers:code+=' c("add_object_variable",'+repr({'blueprint':{'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'},'name':'Quantity'+handler+'Button','object_class':{'refPath':'/Script/UMG.Button'}})+')\n'
code+=' c("write_graph_dsl",{"graph":g,"code":'+repr(s)+'})\n nodes=c("find_nodes",{"graph":g,"title":""})\n return {"nodes":c("get_node_infos",{"nodes":nodes}),"handlers":'+repr(handlers)+'}\n'
Path('apply-hud-dialog-builder-native.py').write_text(code)
