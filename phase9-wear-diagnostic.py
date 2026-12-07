import unreal
m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Localized_Grime_Decal');m.set_editor_property('blend_mode',unreal.BlendMode.BLEND_OPAQUE);unreal.MaterialEditingLibrary.recompile_material(m)
