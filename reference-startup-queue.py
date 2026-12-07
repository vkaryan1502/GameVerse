import unreal,json
R='C:/Users/vk285/Documents/New folder/'
cls=getattr(unreal,'EditorPythonScripting',None) or getattr(unreal,'EditorPythonScriptingLibrary',None)
assert cls,'Editor Python scripting library missing'
cls.set_keep_python_script_alive(True)
exec(compile(open(R+'editor-queue.py').read(),R+'editor-queue.py','exec'),globals())
open(R+'reference-startup-connection.json','w').write(json.dumps({'connected':True,'world':str(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world())},indent=2))
