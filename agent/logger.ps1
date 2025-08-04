# Simple logging utility for PowerShell scripts.
#
# In this example logging is performed using Write-Host but in a
# production environment you might write to a file or Windows
# Event Log.

param(
    [Parameter(Mandatory = $true)]
    [string]$Message,
    [ValidateSet("INFO", "ERROR", "DEBUG")]
    [string]$Level = "INFO"
)

$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
Write-Host "[$timestamp] [$Level] $Message"