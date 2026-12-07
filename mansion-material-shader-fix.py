import unreal as u,json,pathlib,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');r={}
for path in u.EditorAssetLibrary.list_assets('/Game/MansionEstate/Materials/Masters',True,False):
 m=u.load_asset(path)
 if not isinstance(m,u.Material):continue
 edits=0
 for ex in u.ObjectIterator(u.MaterialExpressionComponentMask):
  if ex.get_outer()==m and ex.get_editor_property('a'):
   for k in ['r','g','b']:ex.set_editor_property(k,False)
   ex.set_editor_property('a',True);edits+=1
 if edits:u.MaterialEditingLibrary.recompile_material(m);r[m.get_name()]={'corrected_height_masks':edits,'saved':u.EditorAssetLibrary.save_loaded_asset(m,False)}
(R/'mansion-material-shader-fix.json').write_text(json.dumps(r,indent=2))
