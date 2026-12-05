#!/usr/bin/env python3
"""Script text -> scene JSON + voices. 90% automation layer v1.
Format:
  Guide Uncle: <dialogue Devanagari>
  Larry: <dialogue>
  [Larry aur Karry chalte hain, Doono poonch hilata hai]
Action keywords (Roman Hindi/English): chal/walk, daud/bhaag/run, baith/sit,
has/laugh, gussa/angry, udas/sad, hairan/surprised, ishara/point, wave/haath hil,
thumbs, nod/sir hil, poonch/wag, kood/jump, jeebh/pant, phone, kitab/clipboard.
"""
import json, re, shutil, subprocess, sys, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARS = {
    "guideuncle": {"aliases": ["guide uncle", "giud uncle", "giuduncle", "guideuncle", "uncle", "bujurg", "buzurg", "budha", "old man", "dada", "grandpa", "बुजुर्ग", "बूढ़ा", "दादा"],
                   "voice": "avocado_v2:vdc_22255", "height": 660, "x": 270, "person": True},
    "larry": {"aliases": ["larry", "ladka", "aadmi", "boy", "beta", "bhai", "लड़का", "आदमी", "बेटा", "भाई"], "voice": "avocado_v2:qvd_00325", "height": 560, "x": 540, "person": True},
    "karry": {"aliases": ["karry", "carry", "ladki", "aurat", "girl", "woman", "beti", "behen", "लड़की", "औरत", "बेटी", "बहन"], "voice": "avocado_v2:Vanessa", "height": 560, "x": 770, "person": True},
    "doono": {"aliases": ["doono", "dog", "kutta", "puppy", "कुत्ता", "पिल्ला"], "voice": None, "height": 300, "x": 960, "person": False},
}

DOG_CUES = ["doono", "dog", "kutta", "puppy", "कुत्ता", "पिल्ला", "poonch", "पूँछ"]

def who_in(text):
    t = text.lower()
    if "sab" in t or "all" in t:
        return list(CHARS.keys())
    found = []
    for cid, c in CHARS.items():
        if any(a in t for a in c["aliases"]):
            found.append(cid)
    return found

def person_action(t):
    if any(k in t for k in ["daud", "bhaag", "run", "दौड़"]): return [["run", 70]]
    if any(k in t for k in ["chal", "walk", "चल"]): return [["stroll", 1.0]]
    if any(k in t for k in ["baith", "sit", "बैठ"]): return ["sitOnFloor"]
    if any(k in t for k in ["has", "laugh", "हँस"]): return [["express", "laughing", 0.6]]
    if any(k in t for k in ["gussa", "angry", "गुस्सा"]): return [["express", "angry", 0.6]]
    if any(k in t for k in ["udas", "sad", "उदास"]): return [["express", "sad", 0.6]]
    if any(k in t for k in ["hairan", "surpris", "हैरान"]): return [["express", "surprised", 0.6]]
    if any(k in t for k in ["shock", "sochked", "चौंक", "chaunk"]): return [["express", "shocked", 0.9]]
    if any(k in t for k in ["soch", "think", "सोच"]): return [["express", "thinking", 1.2]]
    if any(k in t for k in ["dar", "scared", "afraid", "डर"]): return [["express", "scared", 1.2]]
    if any(k in t for k in ["rona", "cry", "रो"]): return [["express", "crying", 1.4]]
    if any(k in t for k in ["confus", "samajh nahi", "कन्फ्यूज़"]): return [["express", "confused", 1.0]]
    if any(k in t for k in ["excited", "wah", "वाह"]): return [["express", "excited", 1.0]]
    if any(k in t for k in ["proud", "garv", "गर्व"]): return [["express", "proud", 1.2]]
    if any(k in t for k in ["sharma", "shy", "शर्मा"]): return [["express", "shy", 1.0]]
    if any(k in t for k in ["curious", "jigyasa", "जिज्ञासा"]): return [["express", "curious", 1.0]]
    if any(k in t for k in ["relieved", "bach gaya", "बच गया"]): return [["express", "relieved", 1.2]]
    if any(k in t for k in ["determined", "karunga", "करूँगा"]): return [["express", "determined", 1.0]]
    if any(k in t for k in ["bored", "bor", "बोर"]): return [["express", "bored", 1.2]]
    if any(k in t for k in ["chakkar", "dizzy", "चक्कर"]): return [["express", "dizzy", 1.2]]
    if any(k in t for k in ["bimar", "sick", "बीमार"]): return [["express", "sick", 1.2]]
    if any(k in t for k in ["jalan", "jealous", "जलन"]): return [["express", "jealous", 1.0]]
    if any(k in t for k in ["chinta", "worried", "चिंता"]): return [["express", "worried", 1.0]]
    if any(k in t for k in ["thak", "tired", "थक"]): return [["express", "tired", 1.2]]
    if any(k in t for k in ["neend", "sleepy", "नींद"]): return [["express", "sleepy", 1.6]]
    if any(k in t for k in ["ishara", "point", "इशारा"]): return [["point"]]
    if any(k in t for k in ["samjha", "explain", "समझा"]): return [["point"], ["nod"]]
    if any(k in t for k in ["taali", "cheer", "khushi se uchhal", "ताली"]): return ["cheer"]
    if "phone" in t and any(k in t for k in ["dikha", "show", "दिखा"]): return ["showPhone"]
    if any(k in t for k in ["dar", "scared", "डर"]): return [["express", "scared", 0.6]]
    if any(k in t for k in ["khod", "dig", "खोद"]): return [["point"], ["nod"], ["point"]]
    if any(k in t for k in ["chadh", "climb", "चढ़"]): return [["stroll", 1.0], "cheer"]
    if any(k in t for k in ["gir", "fall", "गिर"]): return [["express", "surprised", 0.6], "sitOnFloor"]
    if any(k in t for k in ["chhup", "hide", "छुप"]): return [["express", "scared", 0.6], "sitOnFloor"]
    if any(k in t for k in ["so jata", "so jati", "sleep", "सो"]): return ["sitOnFloor", ["idle"]]
    if any(k in t for k in ["thappad", "slap", "थप्पड़", "चांटा"]): return [["point"]]
    if any(k in t for k in ["khada", "khade", "stand", "खड़ा", "खड़े"]): return [["idle", 0.6]]
    if any(k in t for k in ["kha", "eat", "खा", "pee", "drink", "paani", "पी"]): return [["point"], ["nod"]]
    if any(k in t for k in ["lad", "fight", "लड़"]): return [["point"], ["run", 50]]
    if any(k in t for k in ["pathar", "lakdi", "stone", "wood", "पत्थर", "लकड़ी"]): return [["point"], "thumbsUp"]
    if any(k in t for k in ["diwar", "wall", "mashaal", "torch", "दीवार", "मशाल"]): return [["point"]]
    if any(k in t for k in ["wave", "haath hil", "हिला", "हाथ"]): return ["wave"]
    if "thumbs" in t: return ["thumbsUp"]
    if any(k in t for k in ["nod", "sir hil"]): return ["nod"]
    return [["idle", 0.6]]

def dog_action(t):
    if any(k in t for k in ["poonch", "wag", "hilata", "hilati", "पूँछ", "हिलाता", "हिलाती"]): return [["wagTail", 6]]
    if any(k in t for k in ["kood", "jump", "कूद"]): return [["jump", 1.2]]
    if any(k in t for k in ["baith", "sit", "बैठ"]): return ["sit"]
    if any(k in t for k in ["daud", "bhaag", "chal", "walk", "run", "दौड़", "चल"]): return [["walk", 2, 140]]
    if any(k in t for k in ["jeebh", "pant", "जीभ"]): return [["pant", 1.0]]
    if any(k in t for k in ["sungh", "sniff", "सूंघ"]): return [["tiltHead"], ["pant", 1.0]]
    if any(k in t for k in ["khod", "dig", "खोद"]): return ["playBow", ["jump", 1.2]]
    if any(k in t for k in ["lot", "roll", "लोट"]): return ["rollOver"]
    if any(k in t for k in ["jhuk", "bow", "झुक"]): return ["playBow"]
    if any(k in t for k in ["has", "khush", "happy"]): return [["jump", 1.2]]
    return [["wagTail", 6]]

EXPRESSION_KEYWORDS = [
    ("shocked", ["शॉक", "चौंक", "shock", "shocked", "chaunk", "sochked"]),
    ("scared", ["डर", "भूत", "dar", "darna", "dara", "scared", "afraid", "bhoot"]),
    ("crying", ["रो", "आँसू", "rona", "ro raha", "ro rahi", "cry", "crying", "aansu"]),
    ("thinking", ["सोच", "soch", "sochna", "think", "thinking", "hmm"]),
    ("confused", ["समझ नहीं", "कन्फ्यूज़", "confus", "samajh nahi", "samajh nhi"]),
    ("curious", ["क्यों", "कैसे", "जिज्ञासा", "kyon", "kyun", "kaise", "curious", "jigyasa"]),
    ("excited", ["वाह", "मज़ा", "wah", "maza", "excited", "mazaa", "शानदार"]),
    ("laughing", ["हँस", "हा हा", "has", "hans", "laugh", "haha"]),
    ("angry", ["गुस्सा", "gussa", "angry", "नाराज़", "naraz"]),
    ("sad", ["उदास", "दुख", "udas", "dukh", "sad"]),
    ("worried", ["चिंता", "परेशान", "chinta", "pareshan", "worried", "tension"]),
    ("surprised", ["अरे", "सच में", "are", "sach me", "surpris", "hairan", "हैरान"]),
    ("proud", ["गर्व", "मैंने किया", "garv", "proud", "maine kiya"]),
    ("shy", ["शर्मा", "शर्म", "sharma", "sharm", "shy"]),
    ("relieved", ["बच गया", "शुक्र", "bach gaya", "shukr", "relieved", "bach gaye"]),
    ("determined", ["करूँगा", "करूंगा", "ज़रूर कर", "karunga", "karungi", "determined", "pakka kar"]),
    ("bored", ["बोर", "bor", "bored", "ऊब"]),
    ("dizzy", ["चक्कर", "chakkar", "dizzy"]),
    ("sick", ["बीमार", "तबीयत", "bimar", "tabiyat", "sick"]),
    ("jealous", ["जलन", "jalan", "jealous"]),
    ("tired", ["थक", "thak", "tired"]),
    ("sleepy", ["नींद", "neend", "sleepy", "sona hai"]),
    ("embarrassed", ["शर्मिंदा", "गलती हो गई", "galti ho gayi", "embarrass"]),
]

def mood_of(text):
    t = text.lower()
    for mood, keys in EXPRESSION_KEYWORDS:
        if any(k in text or k in t for k in keys):
            return mood
    if "?" in text:
        return "curious"
    return "happy"

def tts(text, voice, out, lang="hi"):
    import hashlib
    cache_dir = os.path.join(BASE, "auto", "voice-cache")
    os.makedirs(cache_dir, exist_ok=True)
    cache = os.path.join(cache_dir, hashlib.sha1((voice + "|112|" + lang + "|" + text).encode("utf-8")).hexdigest() + ".wav")
    if os.path.exists(cache):
        shutil.copyfile(cache, out)
        return
    if os.path.exists("/opt/hatch/bin/tts"):
        subprocess.run(["/opt/hatch/bin/tts", "--text", text, "--voice", voice,
                        "--language", lang, "--format", "wav", "--speed", "112", "--output", cache],
                       check=True, stdout=subprocess.DEVNULL)
        d = open(cache, "rb").read()
        open(cache, "wb").write(d[d.find(b"RIFF"):])
    elif shutil.which("espeak-ng"):
        subprocess.run(["espeak-ng", "-v", lang, "-w", cache, text], check=True)
    else:
        raise RuntimeError("TTS nahi mila: Muse TTS ya espeak-ng install karo, ya ready voice WAV files do")
    shutil.copyfile(cache, out)

RATIOS = {(16, 9): (1280, 720, False, {"guideuncle": 660, "larry": 560, "karry": 560, "doono": 300}),
          (9, 16): (1080, 1920, False, {"guideuncle": 1500, "larry": 1450, "karry": 1450, "doono": 800}),
          (1, 1): (1080, 1080, True, {"guideuncle": 780, "larry": 660, "karry": 660, "doono": 360}),
          (4, 5): (1080, 1350, True, {"guideuncle": 780, "larry": 660, "karry": 660, "doono": 360})}

def parse_ratio(lines):
    for line in lines:
        m = re.search(r"(\d+)\s*:\s*(\d+)", line)
        if m and ("ratio" in line.lower() or re.fullmatch(r"(\d+)\s*:\s*(\d+)", line.strip())):
            a, b = int(m.group(1)), int(m.group(2))
            if (a, b) in RATIOS:
                return RATIOS[(a, b)]
            W = 1080; H = int(round(W * b / a)) // 2 * 2
            return (W, H, False, RATIOS[(9, 16)][3] if H > W else RATIOS[(16, 9)][3])
    return RATIOS[(16, 9)]

BACKGROUND_KEYWORDS = [
    ("temple", ["temple", "mandir", "मंदिर"]),
    ("snow", ["snow", "winter", "barf", "sardi", "बर्फ", "सर्दी"]),
    ("underwater", ["underwater", "paani ke andar", "pani ke andar", "samundar ke andar", "machhli", "पानी के अंदर", "समुद्र के अंदर", "मछली"]),
    ("island", ["island", "dweep", "द्वीप", "टापू"]),
    ("palace", ["palace", "mahal", "दरबार"]),
    ("battlefield", ["battle", "war", "yuddh", "युद्ध", "लड़ाई"]),
    ("city", ["city", "shehar", "शहर", "सड़क"]),
    ("hospital", ["hospital", "doctor", "अस्पताल", "डॉक्टर"]),
    ("kitchen", ["kitchen", "rasoi", "रसोई"]),
    ("bedroom", ["bedroom", "bed", "बिस्तर"]),
    ("office", ["office", "दफ्तर", "कार्यालय"]),
    ("airport", ["airport", "plane", "हवाई", "विमान"]),
    ("ship", ["ship", "boat", "naav", "jahaz", "नाव", "जहाज", "कश्ती"]),
    ("sunrise", ["sunrise", "sunset", "subah", "shaam", "सुबह", "शाम"]),
    ("garden", ["garden", "bagicha", "बगीचा", "फूल"]),
    ("space", ["space", "rocket", "moon", "planet", "अंतरिक्ष", "रॉकेट", "चाँद", "ग्रह"]),
    ("dinosaur", ["dinosaur", "volcano", "ज्वालामुखी", "डायनासोर"]),
    ("castle", ["castle", "fort", "king", "किला", "महल", "राजा"]),
    ("amusement", ["amusement", "fair", "mela", "मेला", "झूला"]),
    ("market", ["market", "bazaar", "shop", "बाज़ार", "बाजार", "दुकान"]),
    ("magical", ["magical", "kingdom", "magic", "जादू", "जादुई"]),
    ("railway", ["railway", "train", "station", "रेल", "ट्रेन", "स्टेशन"]),
    ("classroom", ["school", "classroom", "class", "teacher", "स्कूल", "विद्यालय", "कक्षा", "अध्यापक"]),
    ("library", ["library", "books", "book", "पुस्तकालय", "किताब", "किताबें"]),
    ("playground", ["playground", "park", "play", "खेल", "मैदान", "झूला"]),
    ("science", ["science", "lab", "experiment", "विज्ञान", "प्रयोग", "प्रयोगशाला"]),
    ("dam", ["bandh", "dam", "बांध", "three gorges"]),
    ("fields", ["khet", "chawal", "fasal", "rice", "field", "खेत", "चावल", "फसल"]),
    ("river", ["nadi", "river", "yangtze", "नदी", "यांग्त्ज़े", "यांग्त्जे"]),
    ("mountains", ["pahad", "parvat", "glacier", "tibet", "mountain", "पहाड़", "पर्वत", "बर्फ", "ग्लेशियर", "तिब्बत"]),
    ("rain", ["baarish", "barish", "rain", "बारिश", "बरसात"]),
    ("night", ["raat", "night", "chand", "चाँद", "रात", "तारा"]),
    ("sea", ["samundar", "sea", "beach", "समुद्र", "सागर"]),
    ("desert", ["regist", "desert", "रेगिस्तान"]),
    ("cave", ["gufa", "cave", "गुफा"]),
    ("ruins", ["khandhar", "ruins", "purana shahar", "खंडहर", "पुराना शहर"]),
    ("jungle", ["jungle", "jangal", "forest", "जंगल", "वन"]),
    ("village", ["gaon", "village", "गाँव", "गांव"]),
    ("home", ["ghar", "home", "room", "घर", "कमरा"]),
]

def choose_background(lines):
    text = " ".join(lines).lower()
    m = re.search(r"background\s*:\s*([a-z]+)", text)
    if m:
        name = m.group(1)
        aliases = {"nadi": "river", "pahad": "mountains", "khet": "fields", "bandh": "dam", "jangal": "jungle", "gaon": "village", "raat": "night", "baarish": "rain", "samundar": "sea", "gufa": "cave"}
        name = aliases.get(name, name)
        if name in {bg for bg, _ in BACKGROUND_KEYWORDS}:
            return name
    best, best_score = "home", 0
    for bg, words in BACKGROUND_KEYWORDS:
        score = sum(text.count(w) for w in words)
        if score > best_score:
            best, best_score = bg, score
    return best



ANIMATED_FALLBACK = {"temple": "ruins", "snow": "mountains", "winter": "mountains", "ship": "sea",
    "underwater": "sea", "island": "sea", "sunrise": "fields", "garden": "fields",
    "battlefield": "ruins", "palace": "ruins", "castle": "ruins", "ancient": "ruins",
    "classroom": "home", "library": "home", "science": "home", "hospital": "home",
    "kitchen": "home", "bedroom": "home", "office": "home", "city": "village",
    "market": "village", "airport": "village", "railway": "village", "playground": "village",
    "amusement": "village", "space": "night", "dinosaur": "jungle", "magical": "mountains"}
ANIMATED_OK = {"home", "mountains", "river", "fields", "dam", "jungle", "village", "night", "rain", "desert", "sea", "cave", "ruins"}

def choose_background_spec(lines):
    """User ke static background images pehle: backgrounds/ folder me script se match karta
    image mile to wahi lagega, warna animated background fallback rahega taaki kami na ho."""
    import glob as _glob
    chosen = choose_background(lines)
    bg_dir = os.path.join(BASE, "backgrounds")
    vids = sorted(_glob.glob(os.path.join(bg_dir, "*.mp4")) + _glob.glob(os.path.join(bg_dir, "*.webm")) + _glob.glob(os.path.join(bg_dir, "*.mov")))
    if vids:
        text = " ".join(lines).lower()
        for vid in vids:
            stem = os.path.splitext(os.path.basename(vid))[0].lower()
            if stem == chosen or stem.startswith(chosen):
                return {"video": "backgrounds/" + os.path.basename(vid)}
        for vid in vids:
            stem = os.path.splitext(os.path.basename(vid))[0].lower()
            if any(w in text for w in stem.replace("-", " ").split()):
                return {"video": "backgrounds/" + os.path.basename(vid)}
    # video file pehle: backgrounds/<scene>.mp4 mile to wahi lagega (seamless loop)
    vids = sorted(_glob.glob(os.path.join(bg_dir, "*.mp4")))
    for vid in vids:
        stem = os.path.splitext(os.path.basename(vid))[0]
        if stem == chosen or stem.startswith(chosen):
            return {"video": "backgrounds/" + os.path.basename(vid)}
    imgs = sorted(_glob.glob(os.path.join(bg_dir, "*.png")) + _glob.glob(os.path.join(bg_dir, "*.jpg")) + _glob.glob(os.path.join(bg_dir, "*.jpeg")) + _glob.glob(os.path.join(bg_dir, "*.webp")))
    if imgs:
        text = " ".join(lines).lower()
        for img in imgs:
            stem = os.path.splitext(os.path.basename(img))[0].lower()
            if stem == chosen or stem.startswith(chosen):
                return {"image": os.path.join("backgrounds", os.path.basename(img))}
        for img in imgs:
            stem = os.path.splitext(os.path.basename(img))[0].lower()
            if any(w in text for w in stem.replace("-", " ").replace("_", " ").split()):
                return {"image": os.path.join("backgrounds", os.path.basename(img))}
    return {"animated": chosen if chosen in ANIMATED_OK else ANIMATED_FALLBACK.get(chosen, "home")}

def main(script_path, scene_id):
    lines = [l.strip() for l in open(script_path, encoding="utf-8") if l.strip()]
    W, H, CAM, HEIGHTS = parse_ratio(lines)
    full = " ".join(lines).lower()
    lang = "hi" if re.search(r"[\u0900-\u097F]", " ".join(lines)) else "en"  # rule: script me ek bhi Devanagari shabd nahi -> English render
    present = []
    for cid in CHARS:
        if cid in who_in(full):
            present.append(cid)
    # Doono rule: script me dog ho tabhi Doono ayega, warna video me nahi ayega
    if not any(k in full for k in DOG_CUES):
        present = [c for c in present if c != "doono"]
    if not present:
        present = ["larry"]  # Larry is the priority/default character (user, 2026-12-05)
    characters = []
    for cid in present:
        c = CHARS[cid]
        cx = W // 2 if len(present) == 1 else int(c["x"] * W / 1280)
        if c["person"]:
            ch = {"height": HEIGHTS[cid], "id": cid, "name": cid, "x": cx}
            if cid == "guideuncle":
                if "larry" in present: ch["faces"] = "larry"
                if not any(k in full for k in ["samjha", "explain", "समझा", "ishara", "point", "इशारा", "khod", "dig", "खोद", "diwar", "wall", "mashaal", "torch", "दीवार", "मशाल"]):
                    ch["holds"] = "clipboard"
            if cid == "larry":
                if "guideuncle" in present: ch["faces"] = "guideuncle"
                if "phone" in full: ch["holds"] = "phone"
            if cid == "karry":
                if "guideuncle" in present: ch["faces"] = "guideuncle"
            if cid in ("larry", "karry") and any(k in full for k in ["chai", "cup", "paani", "ghada", "पानी", "घड़ा"]):
                ch["holds"] = "cup"
        else:
            ch = {"height": HEIGHTS[cid], "name": cid, "species": cid, "x": cx}
        characters.append(ch)
    script = []
    n = 0
    for line in lines:
        if line.startswith("[") and line.endswith("]"):
            t = line[1:-1].lower()
            targets = [c for c in who_in(t) if c in present] or present
            parts = []
            for cid in targets:
                act = person_action(t) if CHARS[cid]["person"] else dog_action(t)
                if cid == "guideuncle" and ("baith" in t or "sit" in t):
                    act = [["point"]]
                parts.append({"do": act, "who": cid})
            if len(parts) == 1:
                script.append(parts[0])
            else:
                script.append({"together": parts})
            continue
        m = re.match(r"([^:]+):\s*(.+)", line)
        if not m:
            continue
        name, dialogue = m.group(1).strip().lower(), m.group(2).strip()
        cid = next((k for k, c in CHARS.items() if any(a == name or a in name for a in c["aliases"])), None)
        if not cid or not CHARS[cid]["person"]:
            continue
        n += 1
        audio = f"auto-{scene_id}-{n}.wav"
        tts(dialogue, CHARS[cid]["voice"], os.path.join(BASE, audio), lang)
        script.append({"audio": audio, "mood": mood_of(dialogue), "say": dialogue, "who": cid})
    scene = {"background": choose_background_spec(lines), "camera": CAM, "captions": False,
             "characters": characters, "height": H, "id": scene_id,
             "script": script, "seed": 11, "width": W, "gap": 0.15, "slowZoom": True}
    out = os.path.join(BASE, f"scene-{scene_id}.json")
    json.dump(scene, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(out, len(script), "entries")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
