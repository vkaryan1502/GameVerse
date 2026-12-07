exec(open('C:/Users/vk285/Documents/New folder/aim-dot-fix.py').read().split("source=(R/")[0])
fn(P,'FireFromPlayer','''(fn FireFromPlayer ()
 (bind player (Utilities|Casting|CastToBP_Player (Variables|Default|GetWeaponOwner)) (:then
 (bind origin (CallFunction|GetPlayerShotOrigin))
 (bind direction (CallFunction|GetPlayerShotDirection))
 (bind fired (CallFunction|TryFire :AimOrigin origin :AimDirection direction))
 (return fired)) (:CastFailed (return false))))''')
g=graph(H,'UpdateAimDot');source=(R/'aim-dot-apply.py').read_text();a=source.index("fn(H,'UpdateAimDot'");z=source.index("B.compile_blueprint(bps[H],True)",a);chunk=source[a:z]
reset=''
for slot in ['AimDotSlot','AimDotOutlineSlot']:
 reset+='(Layout|CanvasSlot|SetAnchors :self (Variables|Default|Get'+slot+') :InAnchors (Utilities|Struct|MakeAnchors (Math|Vector2D|MakeVector2D 0.5 0.5) (Math|Vector2D|MakeVector2D 0.5 0.5))) (Layout|CanvasSlot|SetPosition :self (Variables|Default|Get'+slot+') :InPosition (Math|Vector2D|MakeVector2D 0.0 0.0)) '
chunk=chunk.replace('(fn UpdateAimDot ()','(fn UpdateAimDot () '+reset)
exec(chunk)
for p,b in bps.items():B.compile_blueprint(b,True);u.EditorAssetLibrary.save_loaded_asset(b,False)
(R/'aim-dot-final.json').write_text(json.dumps({'fire':str(B.read_graph_dsl(graph(P,'FireFromPlayer'))),'hud':str(B.read_graph_dsl(g))},indent=2))
u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()

