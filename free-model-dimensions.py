import json
M=json.load(open('free-model-export-manifest.json'))
for m in M:
 if m['id'] in ['book_encyclopedia_set_01','adjustable_wrench','pipe_wrench','industrial_wall_lamp','hanging_industrial_lamp','wooden_crate_02','old_bed_frame']:print(m['id'],[round(v,2) for v in m['dimensions_cm']])
