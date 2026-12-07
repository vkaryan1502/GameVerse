param([string]$Name,[double]$X,[double]$Y,[double]$Z,[double]$Pitch,[double]$Yaw)
$argsJson=@{captureTransform=@{location=@{x=$X;y=$Y;z=$Z};rotation=@{pitch=$Pitch;yaw=$Yaw;roll=0};scale=@{x=1;y=1;z=1}};annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath='/Script/Engine.Actor'};maxLabels=0};bShowUI=$false}|ConvertTo-Json -Depth 12 -Compress
$r=(& "$PSScriptRoot\ue_rpc.ps1" 'EditorToolset.EditorAppToolset' 'CaptureViewport' $argsJson)|ConvertFrom-Json
foreach($c in $r.result.content){
    if($c.type -eq 'image'){$bytes=$c.data}
    elseif($c.type -eq 'text' -and $c.text.StartsWith('{')){$d=$c.text|ConvertFrom-Json; $bytes=$d.returnValue.image.data}
    if($bytes){[IO.File]::WriteAllBytes((Join-Path $PSScriptRoot $Name),[Convert]::FromBase64String($bytes)); "Saved $Name";break}
}
