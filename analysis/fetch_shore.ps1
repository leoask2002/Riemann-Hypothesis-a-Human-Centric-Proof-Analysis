param([Parameter(Mandatory)][ValidateSet('cone-decls.txt.gz','decls.csv.gz','decl_edges.csv.gz','directories.csv.gz','dominators.tsv.gz')][string]$FileName, [switch]$UsePublicIPv6)
$ErrorActionPreference = 'Stop'
$hashes = @{
    'cone-decls.txt.gz' = 'b0c968a99cd89ab1aa8db9d4af2f69722810903181d6f6094553e3420b02f297'
    'decls.csv.gz' = 'bdfeae289f2db8b279816439049f26ba69ec993af2bab3b30d53340fe02493b9'
    'decl_edges.csv.gz' = '0e450a0120add04c917c574150a2898db6c07c87e1da9623d2eafe506ddc2025'
    'directories.csv.gz' = '454851397c9566e1b9a685798d2c4da26d066daa973f3f69947a396724953089'
    'dominators.tsv.gz' = '8ce2571709b3b3bf7eb3f8344a4e7fc75e994903b7835c283891fb90c813a895'
}
$folder = Join-Path $PSScriptRoot 'data/shore-v0.2.1'
New-Item -ItemType Directory -Force -Path $folder | Out-Null
$dest = Join-Path $folder $FileName
if ((Test-Path -LiteralPath $dest) -and ((Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash -eq $hashes[$FileName])) { Write-Output "$FileName verified"; return }
$curlArguments = @('--fail','--silent','--show-error','--location','--retry','2','--connect-timeout','15','--max-time','1000')
if ($UsePublicIPv6) {
    foreach ($serverName in @('github.com','release-assets.githubusercontent.com','objects.githubusercontent.com')) {
        $addresses = @(Resolve-DnsName $serverName -Type AAAA -DnsOnly -QuickTimeout -Server '2a01:4f8:c2c:123f::1' | Where-Object Type -eq AAAA | Select-Object -ExpandProperty IPAddress)
        if ($addresses.Count -gt 0) {
            $addressList = ($addresses | ForEach-Object { "[$_]" }) -join ','
            $curlArguments += @('--resolve',"${serverName}:443:${addressList}")
        }
    }
}
$url = "https://github.com/james-shore/rh-proof-dependencies/releases/download/v0.2.1/$FileName"
& curl.exe @curlArguments --output "$dest.partial" $url
if ($LASTEXITCODE -ne 0) { throw "Download failed ($LASTEXITCODE) for $FileName" }
if ((Get-FileHash -LiteralPath "$dest.partial" -Algorithm SHA256).Hash -ne $hashes[$FileName]) { throw "Digest mismatch for $FileName" }
Move-Item -Force -LiteralPath "$dest.partial" -Destination $dest
Write-Output "$FileName verified"
