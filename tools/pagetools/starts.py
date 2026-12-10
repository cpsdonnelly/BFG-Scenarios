import sys, re
# Article starts in a Warp Rift issue: pages whose opening text has "<Title> By <Author>" or a scenario/section header.
SECT = r"(Encyclop(?:a)?edia Gothica|Officer.?s Mess|Void Stalker|Tactical Command|The Dry ?Dock|The Forge|Showcase|High Admiral(?:i|t)y|Lock On|Command and Control|Ships? Database|Navis Nobilite|Warp Echoes|Ship Lexicon)"
for fn in sys.argv[1:]:
    t = open(fn, encoding='utf-8', errors='replace').read().split('\f')
    out = []
    for i, p in enumerate(t, 1):
        s = ' '.join(p.split())
        head = s[:420]
        m = re.search(r"([A-Z0-9][\w’'\-:!?,&\.\(\) ]{2,70}?)\s+[Bb][Yy]:?\s+([A-Z“\"'][\w“”\"'’\.\- ]{1,30})", head)
        sec = re.search(SECT, s[:200], re.I)
        scn = bool(re.search(r'(?i)\bbattle ?zone\b', s)) or (bool(re.search(r'(?i)victory conditions', s)) and bool(re.search(r'(?i)\bforces\b|set[- ]?up|deployment', s)))
        if m or scn:
            tag = (sec.group(1)[:12] if sec else '')
            out.append(f"p{i}{'*' if scn else ''}[{tag}] " + (f"{m.group(1)[-60:]} / by {m.group(2)[:24]}" if m else head[:70]))
    print(f"## {fn} ({len(t)-1}p): " + ' ;; '.join(out))
