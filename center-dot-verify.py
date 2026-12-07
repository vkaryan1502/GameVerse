import unreal as u,json
W=u.EditorLevelLibrary.get_pie_worlds(False)[0];cls=u.load_class(None,'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD_C');widgets=u.WidgetBlueprintLibrary.get_all_widgets_of_class(W,cls,False);r=[]
for h in widgets:
 canvas=h.get_widget_from_name('CanvasPanel_2')
 for w in canvas.get_all_children():
  if isinstance(w,u.Border) and isinstance(w.slot,u.CanvasPanelSlot) and w.slot.get_z_order() in [40,41]:
   r.append({'size':str(w.slot.get_size()),'anchor':str(w.slot.get_anchors()),'alignment':str(w.slot.get_alignment()),'visibility':str(w.get_visibility())})
open('C:/Users/vk285/Documents/New folder/center-dot-pie.json','w').write(json.dumps(r,indent=2));u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play()
