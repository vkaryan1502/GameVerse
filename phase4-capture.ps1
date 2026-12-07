param([ValidateSet('02','03','04','05')][string]$Room)
$poses=@{
 '02'=@{x=650;y=-6240;z=1110;pitch=-5;yaw=50}
 '03'=@{x=-1530;y=-2650;z=535;pitch=-3;yaw=90}
 '04'=@{x=1920;y=-3080;z=710;pitch=-3;yaw=-90}
 '05'=@{x=2070;y=-2140;z=535;pitch=-3;yaw=90}
}
$p=$poses[$Room]
$argsObject=@{captureTransform=@{location=@{x=$p.x;y=$p.y;z=$p.z};rotation=@{pitch=$p.pitch;yaw=$p.yaw;roll=0};scale=@{x=1;y=1;z=1}};annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$false}
& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'SetCameraTransform' (@{transform=$argsObject.captureTransform}|ConvertTo-Json -Depth 10 -Compress) | Out-Null
Start-Sleep -Seconds 1
$result=(& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' ($argsObject|ConvertTo-Json -Depth 10 -Compress))|ConvertFrom-Json
$value=$result.result.content[0].text|ConvertFrom-Json
if(!$value.returnValue.image.data){throw 'Viewport capture failed'}
$path=Join-Path $PSScriptRoot ('Room'+$Room+'_Phase4_Preview.png')
[IO.File]::WriteAllBytes($path,[Convert]::FromBase64String($value.returnValue.image.data))
Write-Output $path

