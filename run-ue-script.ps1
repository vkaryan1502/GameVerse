param([string]$Path,[string]$Output='last-ue-script.json')
$arg=@{script=(Get-Content -LiteralPath $Path -Raw)}|ConvertTo-Json -Depth 20 -Compress
$r=(& "$PSScriptRoot\ue_rpc.ps1" 'editor_toolset.toolsets.programmatic.ProgrammaticToolset' 'execute_tool_script' $arg)|ConvertFrom-Json
if($r.result.isError){$r.result.content[0].text; exit 1}
$d=($r.result.content[0].text|ConvertFrom-Json).returnValue
$d|Set-Content -LiteralPath $Output
$p=$d|ConvertFrom-Json
$p|ConvertTo-Json -Depth 5 -Compress
