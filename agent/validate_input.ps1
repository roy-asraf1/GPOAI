# Validate input parameters for GPO operations.

param(
    [Parameter(Mandatory = $true)]
    [string]$JsonPath
)

if (-not (Test-Path $JsonPath)) {
    throw "File not found: $JsonPath"
}