# Collect Windows network configuration and basic path tests.
# Run in PowerShell. This script reads configuration and sends ordinary ping/tracert probes.
# It does not change adapter settings or inject traffic impairment.
$ErrorActionPreference = "Continue"
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$outDir = Join-Path $PSScriptRoot ("../../collected_" + $stamp)
New-Item -ItemType Directory -Path $outDir -Force | Out-Null

ipconfig /all 2>&1 | Out-File (Join-Path $outDir "ipconfig_all.txt") -Encoding utf8
Get-NetAdapter | Format-List * | Out-File (Join-Path $outDir "net_adapters.txt") -Encoding utf8
Get-NetIPConfiguration | Format-List * | Out-File (Join-Path $outDir "ip_configuration.txt") -Encoding utf8
Get-DnsClientServerAddress | Format-List * | Out-File (Join-Path $outDir "dns_servers.txt") -Encoding utf8

# Replace the placeholders with destinations approved for the assignment.
$targets = @(
    @{ Name = "LOCAL_GATEWAY"; Host = "REPLACE_WITH_GATEWAY_IP" },
    @{ Name = "INDIA_REMOTE"; Host = "REPLACE_WITH_REACHABLE_HOST_IN_ANOTHER_INDIAN_CITY" },
    @{ Name = "INTERNATIONAL"; Host = "REPLACE_WITH_REACHABLE_HOST_OUTSIDE_INDIA" }
)

foreach ($target in $targets) {
    if ($target.Host -like "REPLACE_*") {
        "Not run: replace placeholder host first." | Out-File (Join-Path $outDir ($target.Name + "_NOT_RUN.txt"))
        continue
    }
    ping.exe -n 30 $target.Host 2>&1 | Out-File (Join-Path $outDir ($target.Name + "_ping.txt")) -Encoding utf8
    tracert.exe -d $target.Host 2>&1 | Out-File (Join-Path $outDir ($target.Name + "_tracert.txt")) -Encoding utf8
}

Write-Host "Evidence files saved to: $outDir"
Write-Host "Run once at the first time window and again at the second time window."
Write-Host "Review and redact private identifiers before committing these files publicly."
