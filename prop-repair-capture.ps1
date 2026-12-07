param([ValidateSet('Cart','Cabinet')][string]$View)
$p=if($View -eq 'Cart'){@{x=-1880;y=6460;z=365;pitch=-17;yaw=-49}}else{@{x=3010;y=4370;z=165;pitch=-10;yaw=-76}}
$t=@{location=@{x=$p.x;y=$p.y;z=$p.z};rotation=@{pitch=$p.pitch;yaw=$p.yaw;roll=0};scale=@{x=1;y=1;z=1}}
& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'SetCameraTransform' (@{transform=$t}|ConvertTo-Json -Depth 10 -Compress)|Out-Null
Start-Sleep -Seconds 1
$argsObject=@{captureTransform=$t;annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$false}
$r=(& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' ($argsObject|ConvertTo-Json -Depth 10 -Compress))|ConvertFrom-Json
$v=$r.result.content[0].text|ConvertFrom-Json
[IO.File]::WriteAllBytes((Join-Path $PSScriptRoot ('PropRepair_'+$View+'.png')),[Convert]::FromBase64String($v.returnValue.image.data))
