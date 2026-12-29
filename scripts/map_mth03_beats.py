import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth03-mummies-cinema-v2'
with open(os.path.join(PROJ, 'data', 'book_text.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

keys = [
    "woods", "tree house", "ladder", "climbed", "meow", "cat", "collar", "spin", "sunlight",
    "palm", "pyramid", "Nile", "procession", "sled", "gold box", "mirage", "disappeared",
    "entrance", "dark", "torch", "hallway", "tunnel", "scepter", "ghost", "queen", "Hutepi",
    "glasses", "wall", "hieroglyph", "boat", "jug", "cloth", "stairs", "false", "room",
    "scroll", "Book of the Dead", "door", "burial", "glowed", "mummy", "sarcophagus", "coffin",
    "bandages", "Next Life", "vanished", "trapped", "secret", "step", "home", "medallion", "bookmark"
]
cur_ch = None
for sc in scenes:
    if sc['book_page'] != cur_ch:
        cur_ch = sc['book_page']
        cs = [x for x in scenes if x['book_page'] == cur_ch]
        print(f"\n=== CH.{cur_ch:02d}: {sc['chapter']} (idx {cs[0]['index']}..{cs[-1]['index']}, {len(cs)} scenes) ===")
    t = sc['text']
    if sc['index'] in (1, 122, 123, 224, 225, 285, 286, 363, 364, 426, 427, 501, 502, 594, 595, 710, 711, 830, 831, 913) or any(k.lower() in t.lower() for k in keys):
        if len(t) <= 130:
            print(f"  #{sc['index']:03d} ({sc['scene_id']}): {t}")
