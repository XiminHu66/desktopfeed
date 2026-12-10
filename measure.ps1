param([int]$Minutes = 30, [string]$Output = "desktopfeed-perf.csv")
$ErrorActionPreference = "Stop"
$process = Get-Process DesktopFeed | Select-Object -First 1
$cores = [Environment]::ProcessorCount
$watch = [Diagnostics.Stopwatch]::StartNew()
$lastCpu = $process.TotalProcessorTime.TotalSeconds
$lastTime = 0.0
while ($watch.Elapsed.TotalMinutes -lt $Minutes) {
    Start-Sleep -Seconds 10
    $process.Refresh()
    if ($process.HasExited) { throw "DesktopFeed exited during measurement" }
    $elapsed = $watch.Elapsed.TotalSeconds
    $cpu = $process.TotalProcessorTime.TotalSeconds
    [PSCustomObject]@{
        time = (Get-Date).ToString("o")
        pid = $process.Id
        cpu_percent = [Math]::Round(100 * ($cpu-$lastCpu) / (($elapsed-$lastTime)*$cores), 3)
        working_set_mib = [Math]::Round($process.WorkingSet64 / 1MB, 2)
        peak_working_set_mib = [Math]::Round($process.PeakWorkingSet64 / 1MB, 2)
    } | Export-Csv -Path $Output -NoTypeInformation -Append
    $lastCpu = $cpu
    $lastTime = $elapsed
}
