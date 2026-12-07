$poses=@(@{id='North';x=1400;y=-2060;z=720;yaw=-90},@{id='South';x=2800;y=-1180;z=670;yaw=90})
$original=((& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'GetCameraTransform' '{}')|ConvertFrom-Json).result.content[0].text|ConvertFrom-Json
foreach($p in $poses){
 $t=@{location=@{x=$p.x;y=$p.y;z=$p.z};rotation=@{pitch=0;yaw=$p.yaw;roll=0};scale=@{x=1;y=1;z=1}}
 & "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'SetCameraTransform' (@{transform=$t}|ConvertTo-Json -Depth 8 -Compress)|Out-Null
 $argsObject=@{captureTransform=$t;annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$false}
 $r=(& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' ($argsObject|ConvertTo-Json -Depth 10 -Compress))|ConvertFrom-Json
 $v=$r.result.content[0].text|ConvertFrom-Json
 if(!$v.returnValue.image.data){throw 'Capture failed'}
 [IO.File]::WriteAllBytes((Join-Path $PSScriptRoot ('RedFixture_'+$p.id+'_Fixed.png')),[Convert]::FromBase64String($v.returnValue.image.data))
}
& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'SetCameraTransform' (@{transform=$original.returnValue}|ConvertTo-Json -Depth 8 -Compress)|Out-Null
