param([string]$Toolset,[string]$Tool,[string]$Arguments='{}',[switch]$Describe)
$h=@{Accept='application/json, text/event-stream';'Mcp-Session-Id'='5a5d72394e6329bf1ab69eaf5fd351eb'}
if($Describe){$p=@{name='describe_toolset';arguments=@{toolset_name=$Toolset}}}else{$p=@{name='call_tool';arguments=@{toolset_name=$Toolset;tool_name=$Tool;arguments=($Arguments|ConvertFrom-Json)}}}
$b=@{jsonrpc='2.0';id=10;method='tools/call';params=$p}|ConvertTo-Json -Depth 60 -Compress
$r=Invoke-RestMethod 'http://127.0.0.1:8000/mcp' -Method Post -ContentType 'application/json' -Headers $h -Body $b -TimeoutSec 120
if($r.error){throw ($r.error|ConvertTo-Json -Depth 10)}
$r.result.content.text
