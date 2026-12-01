param([string]$OutputDirectory="$PSScriptRoot/out")
$ErrorActionPreference = 'Stop'
Add-Type -Path "$PSScriptRoot/Join.cs"
$directory=(Resolve-Path -LiteralPath $OutputDirectory).Path
[ContextJoin]::Run($directory,'premises')
[ContextJoin]::Run($directory,'users')
[ContextJoin]::Weighted($directory,'premises')
[ContextJoin]::Weighted($directory,'users')
[ContextJoin]::Communities($directory)
