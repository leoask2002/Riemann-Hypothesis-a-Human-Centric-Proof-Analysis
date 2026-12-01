param([string]$Results = "$PSScriptRoot/results", [int]$Threads = 6)
$ErrorActionPreference = 'Stop'
Add-Type -Path "$PSScriptRoot/ReachShells.cs"
[ReachShells]::Run((Resolve-Path -LiteralPath $Results).Path, $Threads)
