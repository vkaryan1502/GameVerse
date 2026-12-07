import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/'
out={}
try:
 bp=unreal.load_asset('/Game/UI/WBP_MainMenu');tree=unreal.find_object(bp,'WidgetTree')
 canvas=unreal.find_object(tree,'CanvasPanel_2');assert canvas
 bg=unreal.new_object(unreal.Border,outer=tree,name='Backdrop');bg.set_brush_color(unreal.LinearColor(0.008,0.012,0.016,0.98));s=canvas.add_child_to_canvas(bg);s.set_anchors(unreal.Anchors(unreal.Vector2D(0,0),unreal.Vector2D(1,1)));s.set_offsets(unreal.Margin(0,0,0,0))
 panel=unreal.new_object(unreal.VerticalBox,outer=tree,name='MenuPanel');s=canvas.add_child_to_canvas(panel);s.set_anchors(unreal.Anchors(unreal.Vector2D(.5,.5),unreal.Vector2D(.5,.5)));s.set_alignment(unreal.Vector2D(.5,.5));s.set_size(unreal.Vector2D(620,700));s.set_position(unreal.Vector2D(0,0))
 def label(name,text,size):
  w=unreal.new_object(unreal.TextBlock,outer=tree,name=name);w.set_text(text);font=w.get_editor_property('font');font.size=size;w.set_font(font);w.set_color_and_opacity(unreal.SlateColor(specified_color=unreal.LinearColor(.76,.82,.79,1)));return w
 panel.add_child_to_vertical_box(label('Title','SHADOW ESCAPE',44)).set_padding(unreal.Margin(0,0,0,12))
 panel.add_child_to_vertical_box(label('Subtitle','UNDERGROUND RESEARCH FACILITY',16)).set_padding(unreal.Margin(0,0,0,30))
 for name,text in [('PlayButton','PLAY'),('ResumeButton','RESUME'),('RestartButton','RESTART RUN'),('SettingsButton','SETTINGS'),('CreditsButton','CREDITS'),('MainMenuButton','MAIN MENU'),('QuitButton','QUIT')]:
  button=unreal.new_object(unreal.Button,outer=tree,name=name);button.set_editor_property('is_variable',True);button.set_background_color(unreal.LinearColor(.08,.13,.13,1));button.add_child(label(name+'Label',text,22));slot=panel.add_child_to_vertical_box(button);slot.set_padding(unreal.Margin(0,5,0,5));button.set_render_scale(unreal.Vector2D(1,1))
 info=label('DetailsText','',16);info.set_editor_property('is_variable',True);info.set_auto_wrap_text(True);panel.add_child_to_vertical_box(info)
 unreal.BlueprintEditorLibrary.compile_blueprint(bp);unreal.EditorAssetLibrary.save_loaded_asset(bp,False);out={'status':str(bp.get_editor_property('status'))}
except Exception:out={'error':traceback.format_exc()}
open(R+'menu-layout-result.json','w').write(json.dumps(out,indent=2))
