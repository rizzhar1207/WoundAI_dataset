# Uploading the binary dataset with Git LFS

The repository currently contains the project structure, metadata, schemas, documentation, and validation/training scripts. The image/mask binaries are not present yet.

## Before uploading
- Confirm that you have permission to redistribute every source dataset.
- The repository is currently public. Anyone can view files pushed here. Change its visibility to private in GitHub Settings before uploading any data that should not be public.
- Do not upload patient-identifying information. Use only appropriately de-identified images and metadata.

## Install Git LFS
Install Git for Windows and Git LFS, then open PowerShell:
```powershell
git lfs install
```

## Clone the repository
```powershell
cd D:\Zetheta
git clone https://github.com/rizzhar1207/WoundAI_dataset.git
cd WoundAI_dataset
```

## Track image and archive files
The repository includes a starter `.gitattributes`. Confirm it tracks the formats in your dataset:
```powershell
git lfs track "*.jpg" "*.jpeg" "*.png" "*.bmp" "*.tif" "*.tiff" "*.webp" "*.zip"
git add .gitattributes
```

## Copy the prepared dataset
Copy the prepared `detection`, `segmentation`, and any approved supporting data folders into this repository. Do not overwrite the repository README or metadata without reviewing differences first. Keep source dataset folders separate when their segmentation taxonomies differ.

## Commit and push
```powershell
git add detection segmentation
git add metadata validation scripts configs
git status
git commit -m "Add approved WoundAI dataset assets"
git push origin main
```

Git LFS transfers the tracked large files separately from ordinary Git blobs. Check your GitHub LFS quota and repository limits before pushing the full dataset. A failed LFS push must be resolved before treating the upload as complete.

## Verify
```powershell
git lfs ls-files
git status
```
Then open the repository on GitHub and confirm that the expected asset folders and files are present. This connector-assisted preparation has not uploaded the binary dataset.