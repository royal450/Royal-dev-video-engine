#!/usr/bin/env python3
"""One-time setup: python install.py
Checks Python packages and system tools, installs what it can.
"""
import pathlib, shutil, subprocess, sys

def run(cmd):
    print(">", " ".join(cmd)); return subprocess.run(cmd).returncode == 0

def main():
    check_only = "--check" in sys.argv
    req = str(pathlib.Path(__file__).with_name("requirements.txt"))
    run([sys.executable, "-m", "pip", "install", "-r", req])
    missing = []
    for c in ["node", "npm", "ffmpeg"]:
        if not shutil.which(c): missing.append(c)
    if not (shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")):
        missing.append("chrome/chromium")
    if not shutil.which("hyperframes") and not check_only:
        run(["npm", "install", "-g", "hyperframes"])
    if missing and not check_only:
        if shutil.which("apt-get"):
            run(["sudo", "apt-get", "update"])
            run(["sudo", "apt-get", "install", "-y", "nodejs", "npm", "ffmpeg", "chromium", "espeak-ng"])
        elif shutil.which("winget"):
            for pkg in ["OpenJS.NodeJS", "Gyan.FFmpeg", "Google.Chrome"]:
                run(["winget", "install", "-e", "--id", pkg])
    build = pathlib.Path(__file__).parent / "character-skill-build" / "tools" / "build.py"
    if build.exists():
        run([sys.executable, str(build)])
    still = [c for c in ["node", "npm", "ffmpeg"] if not shutil.which(c)]
    if still:
        print("Missing tools:", ", ".join(still), "- inhe install karke dobara chalao")
    else:
        print("Ready. Run: python auto/make_video.py auto/test-script.txt demo")
if __name__ == "__main__":
    main()

    # Background images: repo me base64 text me hain taaki clone ke saath download ho jayein.
    import base64 as _b64
    bg_src = pathlib.Path(__file__).parent / "backgrounds-b64"
    bg_dst = pathlib.Path(__file__).parent / "backgrounds"
    if bg_src.is_dir():
        bg_dst.mkdir(exist_ok=True)
        for f in sorted(bg_src.glob("*.b64")):
            (bg_dst / f.name[:-4]).write_bytes(_b64.b64decode(f.read_text()))
        print("Background images ready:", len(list(bg_dst.glob('*'))))
