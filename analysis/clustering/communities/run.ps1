param([string] $OutputDirectory = "$PSScriptRoot/output")
$ErrorActionPreference = "Stop"
Add-Type -Path "$PSScriptRoot/Community.cs"
$folder = (Resolve-Path -LiteralPath $OutputDirectory).Path
[ProofCommunities]::Run($folder, 1.0, "g1")
[ProofCommunities]::Run($folder, 2.0, "g2")
