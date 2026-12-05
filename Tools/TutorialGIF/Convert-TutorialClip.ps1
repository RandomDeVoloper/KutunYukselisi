param(
    [Parameter(Mandatory = $true)]
    [string] $InputPath,

    [Parameter(Mandatory = $true)]
    [string] $Name,

    [double] $StartSeconds = 0,
    [double] $DurationSeconds = 4,
    [string] $OutputDirectory = 'Saved/TutorialCapture/Output'
)

$ErrorActionPreference = 'Stop'

if ($Name -notmatch '^[A-Za-z0-9_-]+$') {
    throw 'Name must contain only letters, numbers, underscores, or hyphens.'
}
if ($StartSeconds -lt 0 -or $DurationSeconds -le 0) {
    throw 'StartSeconds must be nonnegative and DurationSeconds must be positive.'
}

$inputFile = (Resolve-Path -LiteralPath $InputPath).Path
$ffmpeg = (Get-Command ffmpeg -ErrorAction Stop).Source
New-Item -ItemType Directory -Force -Path $OutputDirectory | Out-Null
$outputFolder = (Resolve-Path -LiteralPath $OutputDirectory).Path
$gifPath = Join-Path $outputFolder ($Name + '.gif')
$videoPath = Join-Path $outputFolder ($Name + '.mp4')

$trim = @('-ss', $StartSeconds.ToString('0.###', [Globalization.CultureInfo]::InvariantCulture),
          '-i', $inputFile,
          '-t', $DurationSeconds.ToString('0.###', [Globalization.CultureInfo]::InvariantCulture))

& $ffmpeg -hide_banner -loglevel error -y @trim -an `
    -vf 'fps=24,scale=480:-2:flags=lanczos,format=yuv420p' `
    -c:v libx264 -preset medium -crf 22 -movflags +faststart $videoPath
if ($LASTEXITCODE -ne 0) { throw "MP4 export failed with exit code $LASTEXITCODE" }

& $ffmpeg -hide_banner -loglevel error -y @trim -an `
    -filter_complex 'fps=12,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=3' `
    -loop 0 $gifPath
if ($LASTEXITCODE -ne 0) { throw "GIF export failed with exit code $LASTEXITCODE" }

Get-Item -LiteralPath $gifPath, $videoPath | Select-Object Name, Length, FullName
