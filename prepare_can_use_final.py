import json,ast
source=ast.parse(open('prepare_use_job.py').read())
can=next(ast.literal_eval(n.value) for n in source.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='can' for t in n.targets))
old='(:NewEnumerator1 (return (< (Class|BPPlayer|GetFlashlightPower :self player) (Class|BPPlayer|GetMaxFlashlightPower :self player))))'
new='''(:NewEnumerator1 (Utilities|IsValid (Class|BPPlayer|GetFlashlight :self player)
 (:"Is Valid" (return (< (Class|BPPlayer|GetFlashlightPower :self player) (Class|BPPlayer|GetMaxFlashlightPower :self player))))
 (:"Is Not Valid" (return false))))'''
assert old in can
json.dump({'code':can.replace(old,new)},open('can-use-final.json','w'))
