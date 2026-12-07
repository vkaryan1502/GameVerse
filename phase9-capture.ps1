param([ValidateSet('01','03','07','09','14','16','17','18','Wear')][string]$Room)
$poses=@{
 'Wear'=@{x=3225;y=4450;z=180;pitch=-35;yaw=90}
 '01'=@{x=-1530;y=-6100;z=895;pitch=-4;yaw=90}
 '03'=@{x=-1530;y=-2650;z=535;pitch=-3;yaw=90}
 '07'=@{x=1760;y=405;z=455;pitch=-12;yaw=90}
 '09'=@{x=3070;y=4740;z=175;pitch=-3;yaw=-25}
 '14'=@{x=930;y=6880;z=175;pitch=-3;yaw=-165}
 '16'=@{x=1785;y=3990;z=175;pitch=-3;yaw=90}
 '17'=@{x=-1200;y=5130;z=175;pitch=-3;yaw=0}
 '18'=@{x=1450;y=7050;z=175;pitch=5;yaw=129}
}
$p=$poses[$Room]
$argsObject=@{captureTransform=@{location=@{x=$p.x;y=$p.y;z=$p.z};rotation=@{pitch=$p.pitch;yaw=$p.yaw;roll=0};scale=@{x=1;y=1;z=1}};annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$false}
& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'SetCameraTransform' (@{transform=$argsObject.captureTransform}|ConvertTo-Json -Depth 10 -Compress) | Out-Null
Start-Sleep -Seconds 1
$result=(& "$PSScriptRoot/ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' ($argsObject|ConvertTo-Json -Depth 10 -Compress))|ConvertFrom-Json
$value=$result.result.content[0].text|ConvertFrom-Json
if(!$value.returnValue.image.data){throw 'Viewport capture failed'}
$path=Join-Path $PSScriptRoot ('Room'+$Room+'_Phase9_Preview.png')
[IO.File]::WriteAllBytes($path,[Convert]::FromBase64String($value.returnValue.image.data))
Write-Output $path










