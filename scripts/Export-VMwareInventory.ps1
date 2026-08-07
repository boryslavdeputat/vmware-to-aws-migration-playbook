#Requires -Version 5.1
<#
.SYNOPSIS
  Export VMware inventory via PowerCLI when available; otherwise sample CSV.
#>
param(
  [string]$OutputPath = "./out/inventory.csv",
  [string]$vCenter = "",
  [switch]$SampleIfNoPowerCLI
)
$ErrorActionPreference = "Stop"
function Export-Sample {
  @(
    [pscustomobject]@{Host="esxi01";Name="web01";State="PoweredOn";Generation="vmx-19";ProcessorCount=4;MemoryStartupMB=8192;Disks="[ds1] web01/web01.vmdk|80GB";Criticality=3;Complexity=2;Risk=2;AppOwner="web";TargetWave="1";Disposition="rehost"},
    [pscustomobject]@{Host="esxi01";Name="dc01";State="PoweredOn";Generation="vmx-19";ProcessorCount=4;MemoryStartupMB=16384;Disks="[ds1] dc01/dc01.vmdk|100GB";Criticality=5;Complexity=5;Risk=5;AppOwner="identity";TargetWave="0";Disposition="rehost"}
  )
}
$rows = @()
try {
  if (Get-Module -ListAvailable -Name VMware.PowerCLI) {
    Import-Module VMware.PowerCLI -ErrorAction Stop
    Set-PowerCLIConfiguration -InvalidCertificateAction Ignore -Confirm:$false | Out-Null
    if ($vCenter) { Connect-VIServer -Server $vCenter | Out-Null }
    $rows = foreach ($vm in Get-VM) {
      $disks = ($vm | Get-HardDisk | ForEach-Object { "{0}|{1}GB" -f $_.Filename, [math]::Round($_.CapacityGB,1) }) -join ";"
      [pscustomobject]@{
        Host = $vm.VMHost.Name; Name=$vm.Name; State="$($vm.PowerState)"; Generation=$vm.HardwareVersion
        ProcessorCount=[int]$vm.NumCpu; MemoryStartupMB=[int]$vm.MemoryMB; Disks=$disks
        Criticality=3; Complexity=3; Risk=3; AppOwner=""; TargetWave=""; Disposition="rehost"
      }
    }
  } else { throw "PowerCLI not found" }
} catch {
  Write-Warning "PowerCLI path unavailable ($($_.Exception.Message)); writing sample inventory."
  $rows = Export-Sample
}
$dir = Split-Path -Parent $OutputPath
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
$rows | Export-Csv -Path $OutputPath -NoTypeInformation -Encoding UTF8
Write-Host "Wrote $($rows.Count) -> $OutputPath"
