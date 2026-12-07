param([string]$Name='Mansion_Materials_Front',[double]$X=-950,[double]$Y=-6200,[double]$Z=1580,[double]$Pitch=-14,[double]$Yaw=80)
$session=(Get-Content "$PSScriptRoot\ue-session.txt" -Raw).Trim()
$arg=@{captureTransform=@{location=@{x=$X;y=$Y;z=$Z};rotation=@{pitch=$Pitch;yaw=$Yaw;roll=0};scale=@{x=1;y=1;z=1}};annotations=@{gridSpacing=0;gridExtent=0;gridHeight=0;maxLabelDistance=0;classFilter=@{refPath=''};maxLabels=0};bShowUI=$false}
$payload=@{jsonrpc='2.0';id=52;method='tools/call';params=@{name='call_tool';arguments=@{toolset_name='EditorToolset.EditorAppToolset';tool_name='CaptureViewport';arguments=$arg}}}|ConvertTo-Json -Depth 8
$r=Invoke-RestMethod 'http://127.0.0.1:8000/mcp' -Method Post -Headers @{'Mcp-Session-Id'=$session} -ContentType 'application/json' -Body $payload -TimeoutSec 90
if($r.result.isError){throw $r.result.content[0].text}
$v=($r.result.content[0].text|ConvertFrom-Json).returnValue
[IO.File]::WriteAllBytes((Join-Path $PSScriptRoot ($Name+'.png')),[Convert]::FromBase64String($v.image.data))
Write-Output ('Captured '+$Name)
