#!/usr/bin/env python3
"""Ek command pipeline: script -> autocorrect -> QC -> scene -> render.
Usage: python3 auto/make_video.py script.txt scene-id
"""
import os, shutil, subprocess, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.join(BASE, "character-skill-build")
HF = os.environ.get("HYPERFRAMES") or shutil.which("hyperframes") or "hyperframes"
CHROME = os.environ.get("CHROME_BIN") or shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser") or "chromium"
def run(cmd, cwd=None, env=None):
    r = subprocess.run(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode != 0:
        print(r.stdout[-1500:]); sys.exit(r.returncode)
    return r.stdout
def main(script, scene_id, preview=False):
    script = os.path.abspath(script)
    run(["python3", f"{BASE}/auto/script_autocorrect.py", script])
    corrected = script.replace(".txt", "-corrected.txt")
    run(["python3", f"{BASE}/auto/script_qc.py", corrected])
    run(["python3", f"{BASE}/auto/script_to_scene.py", corrected, scene_id], cwd=BASE)
    run(["python3", "tools/scene.py", "--force", f"{BASE}/scene-{scene_id}.json"], cwd=REPO, env=dict(os.environ, CHROME=CHROME))
    fps = "12" if preview else "24"
    out = f"{BASE}/{scene_id}{'-preview' if preview else ''}.mp4"
    run([HF, "render", "--fps", fps, "-o", out, f"{BASE}/{scene_id}"], env=dict(os.environ, PUPPETEER_EXECUTABLE_PATH=CHROME))
    probe = run(["ffprobe", "-hide_banner", "-show_entries", "format=duration", "-of", "csv=p=0", out])
    print(f"DONE {out} duration={probe.strip()}s")
if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--preview"]
    main(args[0], args[1], preview="--preview" in sys.argv)
