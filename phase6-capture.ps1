param([ValidateSet('09','10','11','12')][string]$Room)
$poses=@{
 '09'=@{x=3070;y=4740;z=175;pitch=-3;yaw=-25}
 '10'=@{x=-2130;y=3190;z=175;pitch=-3;yaw=90}
 '11'=@{x=3060;y=6040;z=175;pitch=-3;yaw=0}
 '12'=@{x=-1280;y=6500;z=355;pitch=-3;yaw=175}
}
$p=$poses[$Room]
$argsObject=@{captureTransform=@{location=@{x=$p.x;y=$p.y;z=$p.z};rotation=@{pitch=$p.pitch;yaw=$p.yaw;roll=0};scale=@{x=1;y=1;z=1}};annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$false}
& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'SetCameraTransform' (@{transform=$argsObject.captureTransform}|ConvertTo-Json -Depth 10 -Compress) | Out-Null
Start-Sleep -Seconds 1
$result=(& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' ($argsObject|ConvertTo-Json -Depth 10 -Compress))|ConvertFrom-Json
$value=$result.result.content[0].text|ConvertFrom-Json
if(!$value.returnValue.image.data){throw 'Viewport capture failed'}
$path=Join-Path $PSScriptRoot ('Room'+$Room+'_Phase6_Preview.png')
[IO.File]::WriteAllBytes($path,[Convert]::FromBase64String($value.returnValue.image.data))
Write-Output $path



