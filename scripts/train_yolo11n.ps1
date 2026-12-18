param(
    [string]$ProjectRoot = "D:\Zetheta\WoundAI_dataset",
    [string]$DataYaml = "D:\Zetheta\WoundAI_dataset\detection\data.yaml",
    [string]$RunName = "yolo11n_combined",
    [int]$Epochs = 100,
    [int]$Batch = 4,
    [int]$ImageSize = 640
)
$ErrorActionPreference = "Stop"
if (-not (Test-Path $DataYaml)) { throw "data.yaml not found: $DataYaml" }
py -m pip install -U ultralytics opencv-python pillow
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed." }
yolo detect train model=yolo11n.pt data="$DataYaml" imgsz=$ImageSize epochs=$Epochs batch=$Batch device=0 workers=4 patience=20 project="$ProjectRoot\runs\woundai" name=$RunName
if ($LASTEXITCODE -ne 0) { throw "YOLO training failed. Check CUDA memory and training logs." }
$Best = Join-Path $ProjectRoot "runs\woundai\$RunName\weights\best.pt"
if (-not (Test-Path $Best)) { throw "Best checkpoint not found: $Best" }
Write-Host "Training completed. Best checkpoint: $Best"
Write-Host "Run test evaluation only after model selection is complete:"
Write-Host "yolo detect val model=`"$Best`" data=`"$DataYaml`" split=test imgsz=$ImageSize device=0"
