# simulate_backup_b.ps1
# Scenario B (IR-2026-0148) — Legitimate backup traffic
# Also writes live alerts to live-alerts.log

$BaseUrl = "http://127.0.0.1:8443"
$LogFile = "live-alerts.log"

function Write-Alert($severity, $source, $message, $detail) {
    $ts = Get-Date -Format "HH:mm:ss"
    "$ts|$severity|$source|$message|$detail" | Add-Content -Path $LogFile -Encoding utf8
}

Write-Host "=== Scenario B traffic simulation ==="
Write-Host "Target: $BaseUrl"
Write-Host "Duration: ~15 minutes (3 backup cycles)"
Write-Host ""

Write-Host "--- Sending normal traffic ---"
try { Invoke-WebRequest -Uri "$BaseUrl/" -UseBasicParsing -TimeoutSec 5 | Out-Null } catch {}
Start-Sleep -Seconds 5

for ($i = 1; $i -le 3; $i++) {
    $backupId = "BK-20261115-{0:D2}" -f $i
    $payload = @{
        backup_id = $backupId
        host      = "OPS-SRV-012"
        size      = 1048576
        status    = "ok"
        timestamp = (Get-Date -Format "yyyy-MM-ddTHH:mm:ss")
    } | ConvertTo-Json -Compress

    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Write-Host "[$ts] POST /api/backup (backup_id=$backupId)"
    try {
        $response = Invoke-WebRequest -Uri "$BaseUrl/api/backup" -Method POST -Body $payload -ContentType "application/json" -UseBasicParsing -TimeoutSec 10
        Write-Host "    -> $($response.StatusCode)"
        Write-Alert "INFO" "BACKUP" "Backup POST received" "OPS-SRV-012 -> 198.51.100.25 | $backupId | 1MB JSON | Acme Backup (legitimate)"
    } catch {
        Write-Host "    -> failed"
    }

    if ($i -lt 3) {
        Write-Host "    Waiting 300 seconds until next backup..."
        Start-Sleep -Seconds 300
    }
}

Write-Alert "INFO" "SIM" "Simulation B complete" "3 backups sent to 198.51.100.25"
Write-Host ""
Write-Host "=== Simulation complete ==="