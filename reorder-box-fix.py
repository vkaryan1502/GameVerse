from pathlib import Path
p=Path('fix-power-box-fitting.py');s=p.read_text();line="  setp(path,{'StorageMotion':0,'StorageAngle':90,'StorageAlpha':0,'StorageGoal':0})\n";s=s.replace(line,'');s=s.replace("  s={'x':scale",line+"  s={'x':scale");p.write_text(s)
