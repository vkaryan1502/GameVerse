param([ValidateSet('01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','Wear')][string]$Room)
$poses=@{
 '02'=@{x=650;y=-6240;z=1110;pitch=-5;yaw=50}
 '04'=@{x=1920;y=-3080;z=710;pitch=-3;yaw=-90}
 '05'=@{x=2070;y=-2140;z=535;pitch=-3;yaw=90}
 '06'=@{x=-1980;y=950;z=535;pitch=-3;yaw=90}
 '08'=@{x=-900;y=2150;z=535;pitch=-3;yaw=-90}
 '10'=@{x=-2130;y=3190;z=175;pitch=-3;yaw=90}
 '11'=@{x=3060;y=6040;z=175;pitch=-3;yaw=0}
 '12'=@{x=-1280;y=6500;z=355;pitch=-3;yaw=175}
 '13'=@{x=660;y=5200;z=175;pitch=-3;yaw=-65}
 '15'=@{x=-1980;y=-520;z=535;pitch=-3;yaw=90}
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
$path=Join-Path $PSScriptRoot ('Room'+$Room+'_ReferenceRework_Preview.png')
[IO.File]::WriteAllBytes($path,[Convert]::FromBase64String($value.returnValue.image.data))
Write-Output $path












