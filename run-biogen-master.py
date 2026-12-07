import pathlib
root=pathlib.Path('C:/Users/vk285/Documents/New folder')
for n in ['build-biogen-b2-layout.py','assemble-biogen-master.py','organize-biogen-b2-overview.py']:
 p=root/n
 exec(compile(p.read_text(encoding='utf-8-sig'),str(p),'exec'),{})
