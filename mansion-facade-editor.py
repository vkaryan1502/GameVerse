import pathlib,unreal as u
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
for name in ['mansion-front-facade.py','verify-mansion-facade.py']:
 p=r/name
 code=p.read_text(encoding='utf-8-sig')
 if name=='mansion-front-facade.py':
  code=code.replace('assert levels.load_level(level)',"assert u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world().get_path_name().startswith(level+'.')")
 exec(compile(code,str(p),'exec'),{})
