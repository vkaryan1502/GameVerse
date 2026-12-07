param([string]$Toolset,[string]$Tool,[string]$Arguments='{}')
$session=(Get-Content -LiteralPath "$PSScriptRoot\ue-session.txt" -Raw).Trim()
$payload=@{jsonrpc='2.0';id=10;method='tools/call';params=@{name='call_tool';arguments=@{toolset_name=$Toolset;tool_name=$Tool;arguments=($Arguments|ConvertFrom-Json -AsHashtable)}}}|ConvertTo-Json -Depth 40
$response=Invoke-RestMethod 'http://127.0.0.1:8000/mcp' -Method Post -Headers @{'Mcp-Session-Id'=$session} -ContentType 'application/json' -Body $payload
$response|ConvertTo-Json -Depth 40
