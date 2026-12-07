param([ValidateSet('06','07','08')][string]$Room)
$poses=@{
 '06'=@{x=-1980;y=950;z=535;pitch=-3;yaw=90}
 '07'=@{x=1760;y=405;z=455;pitch=-12;yaw=90}
 '08'=@{x=-900;y=2150;z=535;pitch=-3;yaw=-90}
}
$p=$poses[$Room]
$argsObject=@{captureTransform=@{location=@{x=$p.x;y=$p.y;z=$p.z};rotation=@{pitch=$p.pitch;yaw=$p.yaw;roll=0};scale=@{x=1;y=1;z=1}};annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$false}
& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'SetCameraTransform' (@{transform=$argsObject.captureTransform}|ConvertTo-Json -Depth 10 -Compress) | Out-Null
Start-Sleep -Seconds 1
$result=(& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' ($argsObject|ConvertTo-Json -Depth 10 -Compress))|ConvertFrom-Json
$value=$result.result.content[0].text|ConvertFrom-Json
if(!$value.returnValue.image.data){throw 'Viewport capture failed'}
$path=Join-Path $PSScriptRoot ('Room'+$Room+'_Phase5_Preview.png')
[IO.File]::WriteAllBytes($path,[Convert]::FromBase64String($value.returnValue.image.data))
Write-Output $path


