$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$data=Get-Content Biogen_B2_layout.json -Raw | ConvertFrom-Json
$rects=@($data.rooms)+@($data.connectors)+@($data.stairs)+@(
    ,@('South reception stub',-240,240,-1160,-800,0)
    ,@('North reception stub',-240,240,800,1160,0)
)
$seen=@{ '02 Reception'=$true }
do {
    $before=$seen.Count
    foreach($a in $rects){
        if(!$seen.ContainsKey([string]$a[0])){continue}
        foreach($b in $rects){
            if($seen.ContainsKey([string]$b[0])){continue}
            $xOverlap=[Math]::Min($a[2],$b[2])-[Math]::Max($a[1],$b[1])
            $yOverlap=[Math]::Min($a[4],$b[4])-[Math]::Max($a[3],$b[3])
            if(($xOverlap -gt 0 -and $yOverlap -ge 0) -or ($yOverlap -gt 0 -and $xOverlap -ge 0)){
                $seen[[string]$b[0]]=$true
            }
        }
    }
} while($seen.Count -ne $before)
if($seen.Count -ne $rects.Count){throw "Disconnected footprints: $($rects.Count-$seen.Count)"}
$bmp=[Drawing.Bitmap]::new(1060,1440)
$g=[Drawing.Graphics]::FromImage($bmp)
$g.Clear([Drawing.ColorTranslator]::FromHtml('#111923'))
$g.SmoothingMode='AntiAlias'
$g.TextRenderingHint='AntiAliasGridFit'
function Brush($hex){[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($hex))}
$white=Brush '#e8f1fa'
$muted=Brush '#a8bbcb'
$teal=Brush '#2a6e73'
$blue=Brush '#27465c'
$low=Brush '#37465a'
$high=Brush '#38566a'
$yellow=Brush '#d9a852'
$edge=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#85a1b7'),1.2)
$font=[Drawing.Font]::new('Segoe UI',12)
$small=[Drawing.Font]::new('Segoe UI',10)
$tag=[Drawing.Font]::new('Segoe UI',13,[Drawing.FontStyle]::Bold)
$header=[Drawing.Font]::new('Segoe UI',26,[Drawing.FontStyle]::Bold)
$g.DrawString('BIOGEN RESEARCH LAB  /  B2',$header,$white,38,25)
$g.DrawString('Level layout  |  North up  |  Unreal units converted to meters',$font,$muted,42,79)
$scale=0.103
function Get-PlanRectangle($r){[Drawing.RectangleF]::new((50+($r[1]+2800)*$scale),(126+(9380-$r[4])*$scale),(($r[2]-$r[1])*$scale),(($r[4]-$r[3])*$scale))}
foreach($r in $rects){
    $b=$low
    if($r[0] -eq '02 Reception'){$b=$teal}
    elseif($r[0] -match 'stair'){$b=$yellow}
    elseif($r[0] -match '^\d\d '){$b=if($r[5] -gt 0){$high}else{$blue}}
    $p=Get-PlanRectangle $r
    $g.FillRectangle($b,$p)
    $g.DrawRectangle($edge,$p.X,$p.Y,$p.Width,$p.Height)
    if($r[0] -match '^\d\d '){
        $n=$r[0].Substring(0,2)
        if($r[0] -like '*Support Bay'){$n='13A'}
        $size=$g.MeasureString($n,$tag)
        $g.DrawString($n,$tag,$white,($p.X+($p.Width-$size.Width)/2),($p.Y+($p.Height-$size.Height)/2))
    }
}
$g.DrawString('ROOM INDEX',$tag,$white,654,144)
$row=181
foreach($r in ($data.rooms | Sort-Object {$_[0]})){
    $g.DrawString($r[0],$font,$white,655,$row)
    $row+=38
}
$row+=33
$g.DrawString('ELEVATION AND CONNECTIONS',$tag,$white,654,$row)
$row+=42
foreach($entry in @('01 starts at -2.04 m','02 through 06 and 13 at 0.00 m','08 and 11 at +2.04 m','07, 09, 10 and 12 at +4.08 m','Gold marks a stair flight','13A is the workshop support bay')){
    $g.DrawString($entry,$small,$muted,654,$row)
    $row+=27
}
$g.DrawLine($edge,657,($row+25),760,($row+25))
$g.DrawString('10 m',$small,$muted,657,($row+30))
$bmp.Save((Join-Path $PWD 'Biogen_B2_Floor_Plan.png'),[Drawing.Imaging.ImageFormat]::Png)
$g.Dispose()
$bmp.Dispose()
"Connected footprints: $($seen.Count)"

