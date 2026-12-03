#!/usr/bin/env python3
"""Script QC engine v1. Checks a script BEFORE render so a bad script
never wastes a render. Characters/designs are locked and never changed;
QC only checks the script. Every run appends to qc-log.jsonl (data loop).
Usage: script_qc.py script.txt
Exit 0 = PASS (warnings ok), 1 = FAIL (errors found).
"""
import json, re, sys, os, datetime

NAMES = {"guide uncle": "guideuncle", "giud uncle": "guideuncle", "guideuncle": "guideuncle",
         "uncle": "guideuncle", "larry": "larry", "karry": "karry", "carry": "karry", "doono": "doono", "dog": "doono", "kutta": "doono", "puppy": "doono",
         "ladka": "larry", "aadmi": "larry", "boy": "larry", "man": "larry", "beta": "larry", "bhai": "larry",
         "ladki": "karry", "aurat": "karry", "girl": "karry", "woman": "karry", "beti": "karry", "behen": "karry",
         "bujurg": "guideuncle", "buzurg": "guideuncle", "budha": "guideuncle", "old man": "guideuncle", "dada": "guideuncle", "grandpa": "guideuncle"}
ACTION_WORDS = ["daud", "bhaag", "run", "chal", "walk", "baith", "sit", "has", "laugh", "gussa",
                "angry", "udas", "sad", "hairan", "surpris", "ishara", "point", "wave", "haath hil",
                "thumbs", "nod", "sir hil", "poonch", "wag", "kood", "jump", "jeebh", "pant", "khush",
                "पूँछ", "चल", "बैठ", "हँस", "दौड़", "कूद", "गुस्सा", "उदास", "हैरान", "इशारा", "जीभ", "खुश",
                "khod", "chadh", "gir", "chhup", "sleep", "eat", "drink", "paani", "lad", "pathar", "lakdi",
                "diwar", "mashaal", "sungh", "samjha", "taali", "खोद", "चढ़", "गिर", "छुप", "सो", "खा",
                "पी", "लड़", "पत्थर", "लकड़ी", "दीवार", "मशाल", "सूंघ", "समझा", "ताली", "हिला", "मुस्कुरा"]
DEVANAGARI = re.compile(r"[\u0900-\u097F]")

def check(path):
    lines = [l.rstrip("\n") for l in open(path, encoding="utf-8")]
    errors, warnings = [], []
    dialogues = actions = 0
    seen_names = set()
    english_mode = not DEVANAGARI.search(" ".join(lines))  # rule: ek bhi Devanagari shabd nahi -> English script
    for i, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line:
            continue
        if "ratio" in line.lower() and re.search(r"\d+\s*:\s*\d+", line):
            continue
        if line.startswith("["):
            if not line.endswith("]"):
                errors.append(f"Line {i}: action line ka bracket band nahi hai -> {line}")
                continue
            actions += 1
            t = line[1:-1].lower()
            if not any(k in t for k in ACTION_WORDS):
                warnings.append(f"Line {i}: action samajh nahi aaya (library me nahi?) -> {line}")
            if not any(n in t for n in NAMES) and "sab" not in t:
                warnings.append(f"Line {i}: action me character ka naam nahi hai -> {line}")
            verbs = sum(1 for k in ["daud", "chal", "baith", "has", "kood"] if k in t)
            if verbs > 2:
                warnings.append(f"Line {i}: ek line me bahut action hain, alag lines me rakho -> {line}")
            continue
        m = re.match(r"([^:]+):\s*(.+)", line)
        if not m:
            warnings.append(f"Line {i}: format samajh nahi aaya (Naam: dialogue ya [action] rakho) -> {line}")
            continue
        name, dialogue = m.group(1).strip().lower(), m.group(2).strip()
        cid = NAMES.get(name)
        if cid is None:
            errors.append(f"Line {i}: naam galat hai '{m.group(1).strip()}' (Larry, Karry, Doono, Guide Uncle rakho)")
            continue
        seen_names.add(cid)
        if cid == "doono":
            errors.append(f"Line {i}: Doono ko dialogue diya hai, Doono silent hai -> {line}")
            continue
        dialogues += 1
        if not english_mode and not DEVANAGARI.search(dialogue):
            errors.append(f"Line {i}: dialogue Devanagari Hindi me nahi hai, voice galat ban sakti hai -> {line}")
        words = len(dialogue.split())
        if words > 14:
            warnings.append(f"Line {i}: dialogue lamba hai ({words} shabd), chhota karo -> {line}")
        if dialogue.count("।") + dialogue.count("!") + dialogue.count("?") > 2:
            warnings.append(f"Line {i}: ek line me bahut vaakya hain, alag lines me rakho -> {line}")
    if dialogues == 0:
        errors.append("Script me koi dialogue nahi hai")
    if actions == 0:
        warnings.append("Script me koi action line nahi hai, video static lagega")
    score = max(0, 100 - 25 * len(errors) - 8 * len(warnings))
    status = "FAIL" if errors else "PASS"
    log = {"time": datetime.datetime.now().isoformat(timespec="seconds"), "script": os.path.basename(path),
           "status": status, "score": score, "errors": errors, "warnings": warnings,
           "dialogues": dialogues, "actions": actions, "characters": sorted(seen_names)}
    logpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qc-log.jsonl")
    with open(logpath, "a", encoding="utf-8") as f:
        f.write(json.dumps(log, ensure_ascii=False) + "\n")
    print(f"QC {status} | Score {score}/100 | Dialogues {dialogues} | Actions {actions} | Characters {', '.join(sorted(seen_names)) or '-'}")
    for e in errors: print("ERROR:", e)
    for w in warnings: print("WARN:", w)
    if status == "PASS": print("Script render ke liye ready hai.")
    return 0 if status == "PASS" else 1

if __name__ == "__main__":
    sys.exit(check(sys.argv[1]))
