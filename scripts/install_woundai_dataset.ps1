param(
    [string]$ProjectRoot = "D:\Zetheta\WoundAI",
    [string]$PartsFolder = "D:\Zetheta\WoundAI\WoundAI_Combined_Dataset_Parts"
)
$ErrorActionPreference = "Stop"
$Target = Join-Path $ProjectRoot "WoundAI_Combined_Dataset"
if (-not (Test-Path $PartsFolder)) { throw "Parts folder not found: $PartsFolder" }
$Parts = Get-ChildItem -LiteralPath $PartsFolder -Filter "WoundAI_Combined_Dataset_Part_*.zip" | Sort-Object Name
if ($Parts.Count -ne 12) { throw "Expected 12 ZIP parts, found $($Parts.Count). Download all 12 parts first." }
if (Test-Path $Target) {
    $BackupName = "WoundAI_Combined_Dataset_backup_" + (Get-Date -Format "yyyyMMdd_HHmmss")
    Rename-Item -LiteralPath $Target -NewName $BackupName
    Write-Host "Existing dataset backed up as $BackupName"
}
New-Item -ItemType Directory -Force -Path $ProjectRoot | Out-Null
foreach ($Part in $Parts) {
    Write-Host "Extracting $($Part.Name)..."
    Expand-Archive -LiteralPath $Part.FullName -DestinationPath $ProjectRoot -Force
}
$Validator = Join-Path $Target "validate_woundai_detection.py"
if (-not (Test-Path $Validator)) { throw "Validation script not found: $Validator" }
Write-Host "Running WoundAI dataset validation..."
py $Validator $Target
if ($LASTEXITCODE -ne 0) { throw "Validation reported errors. Check validation\local_validation_report.txt" }
Write-Host "Dataset extracted and validation passed."
