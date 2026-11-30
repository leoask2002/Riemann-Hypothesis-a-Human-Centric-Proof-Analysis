param(
    [Parameter(Mandatory)][ValidateSet('edges.parquet','constants.parquet')][string]$FileName,
    [switch]$UsePublicIPv6,
    [int64]$StartByte = -1,
    [int64]$EndByte = -1
)
$ErrorActionPreference = 'Stop'
$sha = @{
    'edges.parquet' = '423a8dfe2150b5a5937679a5822f1477b7d10f241702afc6abd254813203aaae'
    'constants.parquet' = 'ba43068ff85ee20b3e8aa11f9437dc7976233a0bf56937d0553e4fe487aa132a'
}
$outdir = Join-Path $PSScriptRoot 'data/shore-v0.2.1'
New-Item -ItemType Directory -Force $outdir | Out-Null
$dest = Join-Path $outdir $FileName
if ((Test-Path -LiteralPath $dest) -and ((Get-FileHash -LiteralPath $dest).Hash -eq $sha[$FileName])) {
    Write-Output "$FileName verified"
    return
}
$transfer = @('--silent','--show-error','--fail','--location','--retry','2','--continue-at','-','--connect-timeout','15','--max-time','1600')
if ($UsePublicIPv6) {
    foreach ($domain in @('github.com','release-assets.githubusercontent.com','objects.githubusercontent.com')) {
        $answers = @(Resolve-DnsName $domain -Type AAAA -DnsOnly -QuickTimeout -Server '2a01:4f8:c2c:123f::1' |
            Where-Object Type -eq AAAA | Select-Object -ExpandProperty IPAddress |
            Sort-Object { if ($_ -like '2a00:1098:2b:*') { 0 } else { 1 } })
        if ($answers.Count) {
            $addressList = ($answers | ForEach-Object { "[$_]" }) -join ','
            $transfer += @('--resolve', "${domain}:443:${addressList}")
        }
    }
}
$url = "https://github.com/james-shore/rh-proof-dependencies/releases/download/v0.2.1/$FileName"
if (($StartByte -ge 0) -or ($EndByte -ge 0)) {
    if ($StartByte -lt 0 -or $EndByte -lt $StartByte) { throw 'Invalid byte range' }
    $part = "$dest.$StartByte-$EndByte.part"
    $transfer = $transfer | Where-Object { $_ -ne '--continue-at' -and $_ -ne '-' }
    & curl.exe @transfer --range "$StartByte-$EndByte" --output $part $url
    if ($LASTEXITCODE -or (Get-Item -LiteralPath $part).Length -ne ($EndByte-$StartByte+1)) {
        throw "Incomplete range $StartByte..$EndByte"
    }
    return
}
& curl.exe @transfer --output "$dest.partial" $url
if ($LASTEXITCODE) { throw "Download of $FileName exited $LASTEXITCODE" }
if ((Get-FileHash -LiteralPath "$dest.partial").Hash -ne $sha[$FileName]) { throw "Checksum mismatch for $FileName" }
Move-Item -Force -LiteralPath "$dest.partial" -Destination $dest
Write-Output "$FileName downloaded and verified"
