#Requires -Version 5.1
<#
.SYNOPSIS
  Prints a DC promotion readiness checklist and optional pre-checks on a Windows server.
#>
param([switch]$RunLocalChecks)
$items = @(
  "Static private IP set",
  "DNS points to existing healthy DC temporarily",
  "Disk free > 30 GB",
  "Time sync configured",
  "AD DS role install planned",
  "Cloud site/subnet created in AD Sites and Services",
  "NSG/SG allows AD ports from member subnets only",
  "No public IP",
  "Backup policy assigned",
  "Monitoring agent installed"
)
Write-Host "=== Cloud DC checklist ===" -ForegroundColor Green
$i=1; foreach ($x in $items) { Write-Host ("[{0}] {1}. {2}" -f " ", $i, $x); $i++ }
if ($RunLocalChecks) {
  Write-Host "`nLocal quick facts:" -ForegroundColor Cyan
  ipconfig | Select-String "IPv4"
  Get-PSDrive C | Format-List Used,Free
}
