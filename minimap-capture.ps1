$p=@{captureTransform=@{location=@{x=-1500;y=-6000;z=900};rotation=@{pitch=0;yaw=90;roll=0};scale=@{x=1;y=1;z=1}};annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$true}
$r=(& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' ($p|ConvertTo-Json -Depth 10 -Compress))|ConvertFrom-Json
$v=$r.result.content[0].text|ConvertFrom-Json
if(!$v.returnValue.image.data){throw 'Capture failed'}
[IO.File]::WriteAllBytes((Join-Path $PSScriptRoot 'Minimap_Runtime_Preview.png'),[Convert]::FromBase64String($v.returnValue.image.data))
