import pathlib,unreal as u
root=pathlib.Path('C:/Users/vk285/Documents/New folder')
target='/Game/ResearchFacility/Maps/LVL_ResearchFacility'
levels=u.get_editor_subsystem(u.LevelEditorSubsystem)
assert levels.new_level_from_template(target,'/Game/Maps/LVL_ResearchFacility')
for name in ['build-biogen-b2-layout.py','assemble-biogen-master.py']:
 p=root/name
 source=p.read_text(encoding='utf-8-sig')
 source=source.replace("report={'placed':",f"level={target!r}\nreport={{'placed':",1)
 exec(compile(source,str(p),'exec'),{})
