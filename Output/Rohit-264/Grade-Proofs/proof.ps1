param([string]$ff)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
& node looks.cjs
if($LASTEXITCODE){throw 'lattice'}
$names='01-Daylight','02-Teal-Copper','03-Golden-Hour','04-Blue-Steel','05-Olive-Film','06-Burgundy'
foreach ($name in $names){
 $n=$name.Substring(0,2)
 $graph="[0:v]format=gbrp16le,split=4[f][bg][base][screen];[f]lut3d=file=$n-face.cube:interp=tetrahedral[a];[bg]lut3d=file=$n-room.cube:interp=tetrahedral[b];[1:v]format=gbrp16le[gate];[a][b][gate]maskedmerge[gr];[screen]colorchannelmixer=.34:.36:.05:0:.16:.60:.06:0:.16:.38:.30:0,format=gbrp16le[dim];[3:v]format=gbrp16le[rect];[gr][dim][rect]maskedmerge[correct];[2:v]format=gbrp16le[cap];[correct][base][cap]maskedmerge,format=rgb24[proof]"
 & $ff -y -loglevel error -filter_complex_threads 3 -i 'V4-103.png' -i 'zones.png' -i 'caption.png' -i 'screen.png' -filter_complex $graph -map '[proof]' -frames:v 1 "$name.png"
 if($LASTEXITCODE){throw $name}
}
$inputs=@();foreach ($name in $names){$inputs+=@('-i',"$name.png")}
& $ff -nostdin -y -loglevel error -filter_complex_threads 3 @inputs -filter_complex '[0][1][2]hstack=3[r1];[3][4][5]hstack=3[r2];[r1][r2]vstack=2,scale=1080:1280:flags=lanczos' -frames:v 1 -q:v 2 'inspect.jpg'

