import json
def run():
 B='editor_toolset.toolsets.blueprint.BlueprintTools.';bp={'refPath':'/Game/UI/WBP_NoteReader.WBP_NoteReader'};g=execute_tool(B+'add_function_graph',json.dumps({'blueprint':bp,'graph_name':'FitDocumentImage'}))['returnValue'];code='''(fn FitDocumentImage ()
 (bind texture (Class|BPInteractableNote|GetNoteImage :self (Variables|Default|GetCurrentNote)))
 (bind width (Rendering|Texture|GetSizeX :self texture)) (bind height (Rendering|Texture|GetSizeY :self texture))
 (bind scale (Math|Float|Min(Float) (/ 358.0 width) (/ 486.0 height)))
 (bind slot (Slot|SlotasCanvasSlot :Widget (Variables|Default|GetDocumentImage)))
 (Layout|CanvasSlot|SetSize :self slot :InSize (Math|Vector2D|MakeVector2D (* width scale) (* height scale)))
 (Layout|CanvasSlot|SetPosition :self slot :InPosition (Math|Vector2D|MakeVector2D (+ 65.0 (* (- 358.0 (* width scale)) 0.5)) (+ 92.0 (* (- 486.0 (* height scale)) 0.5)))))'''
 return execute_tool(B+'write_graph_dsl',json.dumps({'graph':g,'code':code}))

