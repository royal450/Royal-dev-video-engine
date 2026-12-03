foreach ($c in @("python","node","npm","ffmpeg")) { if (-not (Get-Command $c -ErrorAction SilentlyContinue)) { Write-Host "Missing: $c" } }
if (-not (Get-Command hyperframes -ErrorAction SilentlyContinue)) { npm install -g hyperframes }
Write-Host "Setup check done. Run: python auto/make_video.py auto/test-script.txt demo"
