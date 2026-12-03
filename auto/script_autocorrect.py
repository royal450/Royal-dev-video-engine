#!/usr/bin/env python3
"""Auto-correct mode: script ko fail nahi karta, sudhaar kar corrected copy
banata hai. Original safe rehta hai. Hard stop sirf tab jab script empty ho
ya koi usable dialogue hi na bache. Characters/designs kabhi nahi badalte.
Usage: script_autocorrect.py script.txt  -> script-corrected.txt + report
"""
import difflib, json, os, re, sys, datetime

NAMES = {"guide uncle": "Guide Uncle", "giud uncle": "Guide Uncle", "guideuncle": "Guide Uncle",
         "uncle": "Guide Uncle", "larry": "Larry", "karry": "Karry", "carry": "Karry", "doono": "Doono"}
VERBS = ["daud", "chal", "baith", "has", "kood", "gussa", "udas", "hairan", "ishara", "wave", "poonch", "jeebh"]
ACTION_MAP = {"cycle": "chalta hai", "bike": "chalta hai", "udta": "koodta hai", "naachta": "koodta hai"}
ROMAN_MAP = {"aaj": "आज", "hum": "हम", "kahani": "कहानी", "sunenge": "सुनेंगे", "suno": "सुनो",
             "wah": "वाह", "shuru": "शुरू", "karo": "करो", "mujhe": "मुझे", "bhi": "भी",
             "sunni": "सुननी", "hai": "है", "doston": "दोस्तों", "maza": "मज़ा", "aayega": "आएगा",
             "sabko": "सबको", "sab": "सब", "milkar": "मिलकर", "bahut": "बहुत", "lambi": "लंबी",
             "baatein": "बातें", "hongi": "होंगी", "khush": "खुश", "honge": "होंगे", "mera": "मेरा",
             "pakka": "पक्का", "wala": "वाला", "promise": "वादा", "jisme": "जिसमें", "saari": "सारी"}
DEVANAGARI = re.compile(r"[\u0900-\u097F]")

ROLE_ELDER = {"bujurg", "buzurg", "budha", "old", "dada", "grandpa", "बुजुर्ग", "बूढ़ा", "दादा"}
ROLE_FEMALE = {"ladki", "aurat", "girl", "woman", "female", "beti", "behen", "लड़की", "औरत", "बेटी", "बहन"}
ROLE_MALE = {"ladka", "aadmi", "boy", "man", "male", "beta", "bhai", "लड़का", "आदमी", "बेटा", "भाई"}

def fix_name(name, dialogue=""):
    key = name.strip().lower()
    if key in NAMES: return NAMES[key], None
    tokens = set(re.split(r"[^\w\u0900-\u097F]+", key)) - {""}
    # Role rule: bujurg/old man -> Guide Uncle, female -> Karry, male -> Larry
    if tokens & ROLE_ELDER: return "Guide Uncle", f"role se assign: '{name.strip()}' -> 'Guide Uncle'"
    if tokens & ROLE_FEMALE: return "Karry", f"role se assign: '{name.strip()}' -> 'Karry'"
    if tokens & ROLE_MALE: return "Larry", f"role se assign: '{name.strip()}' -> 'Larry'"
    d = dialogue.lower()
    if any(k in d for k in ["rahi", "karti", "gayi", "ti hoon", "रही", "करती", "गयी", "गई", "ती हूँ", "ती है"]): return "Karry", f"role se assign: '{name.strip()}' -> 'Karry'"
    if any(k in d for k in ["raha", "karta", "gaya", "ta hoon", "रहा", "करता", "गया", "ता हूँ", "ता है"]): return "Larry", f"role se assign: '{name.strip()}' -> 'Larry'"
    close = difflib.get_close_matches(key, list(NAMES), n=1, cutoff=0.6)
    if close: return NAMES[close[0]], f"naam sudhara: '{name.strip()}' -> '{NAMES[close[0]]}'"
    return None, f"naam samajh nahi aaya: '{name.strip()}'"

def to_devanagari(text):
    out, changed = [], False
    for w in text.split():
        clean = w.strip("!?.।,").lower()
        if clean in ROMAN_MAP:
            out.append(w.replace(w.strip("!?.।,"), ROMAN_MAP[clean])); changed = True
        else:
            out.append(w)
    return " ".join(out), changed

def split_dialogue(name, dialogue):
    words = dialogue.split()
    if len(words) <= 14: return [f"{name}: {dialogue}"]
    parts, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 10 and w.endswith(("।", "!", "?", ",")):
            parts.append(" ".join(cur)); cur = []
    if cur: parts.append(" ".join(cur))
    if len(parts) == 1:
        mid = len(words) // 2
        parts = [" ".join(words[:mid]), " ".join(words[mid:])]
    return [f"{name}: {p}" for p in parts]

def main(path):
    lines = [l.rstrip("\n") for l in open(path, encoding="utf-8")]
    fixed, notes = [], []
    dialogues = 0
    has_action = False
    first_name = None
    english_mode = not DEVANAGARI.search(" ".join(lines))  # rule: ek bhi Devanagari shabd nahi -> English, convert mat karo
    for i, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line: continue
        if "ratio" in line.lower() and re.search(r"\d+\s*:\s*\d+", line):
            fixed.append(line); continue
        if line.startswith("["):
            if not line.endswith("]"):
                line += "]"; notes.append(f"Line {i}: bracket band kiya")
            t = line[1:-1].lower()
            for bad, good in ACTION_MAP.items():
                if bad in t:
                    line = line.replace(bad, good); t = line[1:-1].lower()
                    notes.append(f"Line {i}: unknown action '{bad}' ko '{good}' me badla")
            verbs = [v for v in VERBS if v in t]
            if len(verbs) > 2:
                who = "Larry" if "larry" in t else ("Karry" if "karry" in t else "Sab")
                for v in verbs[:3]:
                    fixed.append(f"[{who} {v}ta hai]" if v not in ("poonch", "jeebh") else f"[Doono {v} hilata hai]")
                notes.append(f"Line {i}: zyada actions ko alag lines me baanta")
            else:
                fixed.append(line)
            has_action = True
            continue
        m = re.match(r"([^:]+):\s*(.+)", line)
        if not m:
            fixed.append("[Larry aur Karry chalte hain, Doono poonch hilata hai]")
            notes.append(f"Line {i}: format galat tha, default action lagaya")
            has_action = True
            continue
        name, dialogue = m.group(1), m.group(2).strip()
        good, note = fix_name(name, dialogue)
        if note: notes.append(f"Line {i}: {note}")
        if good is None: continue
        if good == "Doono":
            fixed.append("[Doono poonch hilata hai]")
            notes.append(f"Line {i}: Doono ka dialogue silent reaction me badla")
            has_action = True
            continue
        if not english_mode and not DEVANAGARI.search(dialogue):
            dialogue, changed = to_devanagari(dialogue)
            notes.append(f"Line {i}: dialogue Devanagari me badla" if changed else f"Line {i}: dialogue Roman hai, warning ke saath rakha")
        if first_name is None: first_name = good
        new_lines = split_dialogue(good, dialogue)
        if len(new_lines) > 1: notes.append(f"Line {i}: lamba dialogue {len(new_lines)} lines me baanta")
        fixed.extend(new_lines); dialogues += len(new_lines)
    if dialogues == 0:
        print("HARD STOP: script me koi usable dialogue nahi bacha. Render nahi hoga.")
        return 1
    if not has_action:
        fixed.append(f"[{first_name or 'Guide Uncle'} khada hai]")
        notes.append("Koi action nahi tha, default action lagaya")
    out = path.replace(".txt", "-corrected.txt")
    open(out, "w", encoding="utf-8").write("\n".join(fixed) + "\n")
    log = {"time": datetime.datetime.now().isoformat(timespec="seconds"), "script": os.path.basename(path),
           "mode": "autocorrect", "corrections": notes, "dialogues": dialogues}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "qc-log.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(log, ensure_ascii=False) + "\n")
    print(f"Corrected script: {out}")
    print(f"Corrections: {len(notes)}")
    for n in notes: print("-", n)
    print("Production chalegi, script fail nahi hua.")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
