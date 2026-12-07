import unreal
x=unreal.MergeStaticMeshActorsOptions()
open('C:/Users/vk285/Documents/New folder/phase8-merge-options.txt','w').write(str(x)+'\n'+str(unreal.MergeStaticMeshActorsOptions.__doc__)+'\n'+str(unreal.MeshMergingSettings.__doc__))
