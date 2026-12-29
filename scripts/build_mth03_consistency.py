import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth03-mummies-cinema-v2'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_SESSION = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'

STYLE = (
    "Ultra-realistic 35mm Kodak live-action cinema production reference sheet, "
    "natural film grain, authentic skin and fabric textures, neutral studio lighting, "
    "strictly NO anime, NO cartoon, NO illustration, NO CGI look, NO text labels or watermarks in the art area"
)
MARGIN = (
    "CRITICAL LAYOUT: Left 84% of the 16:9 canvas holds the clean multi-panel reference sheet; "
    "Right 16% of the entire 16:9 canvas is a COMPLETELY EMPTY pure solid white (#FFFFFF) blank margin for watermark isolation (ZERO art, ZERO borders, ZERO text in the right 16%)."
)

CHARACTERS = [
    {
        "id": "c01_jack",
        "name": "Jack (잭)",
        "role": "8세 주인공 · 안경 · 아침 탐험 복장",
        "height_cm": 128,
        "wardrobe_note": "올리브 카키 반팔 티셔츠, 짙은 청바지, 운동화, 갈색 가죽 백팩, 둥근 뿔테 안경 (5장 잠시 벗음)",
        "image": "assets/characters/c01_jack.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Character turnaround reference sheet of Jack, an 8-year-old American boy with messy dark-brown hair, "
            "curious hazel eyes behind round tortoiseshell glasses, wearing a clean olive-green cotton short-sleeve t-shirt, dark-blue jeans, "
            "comfortable sneakers, and a worn brown leather backpack. Front view, 3/4 view, side profile, and close-up face portrait. Pure neutral light-grey studio backdrop."
        ),
    },
    {
        "id": "c02_annie",
        "name": "Annie (애니)",
        "role": "7세 여동생 · 양갈래 · 아침 탐험 복장",
        "height_cm": 120,
        "wardrobe_note": "따뜻한 코랄 레드 반팔 티셔츠, 청바지, 가벼운 운동화, 금발 양갈래 머리",
        "image": "assets/characters/c02_annie.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Character turnaround reference sheet of Annie, a 7-year-old American girl with bright blonde hair tied in twin pigtails, "
            "bright adventurous smile, wearing a warm coral-red casual cotton t-shirt, medium-blue jeans, and clean canvas sneakers. "
            "Front view, 3/4 view, side profile, and close-up face portrait. Pure neutral light-grey studio backdrop."
        ),
    },
    {
        "id": "c03_black_cat",
        "name": "The Royal Black Cat (황금 목걸이 검은 고양이)",
        "role": "피라미드로 안내하는 신비로운 고대 이집트 고양이",
        "height_cm": 32,
        "wardrobe_note": "윤기 나는 매끈한 검은 털, 황금빛 초록 눈, 목에 두른 넓은 고대 이집트 황금 목걸이",
        "image": "assets/characters/c03_black_cat.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Multi-angle live-action animal reference sheet of a sleek regal ancient Egyptian black cat "
            "with glossy jet-black short fur, slender graceful build, piercing luminous golden-green eyes, and a wide hammered-gold ancient Egyptian royal collar around its neck: "
            "sitting front view, walking side profile, alert crouched pose, and close-up portrait showing the gold collar. Pure neutral studio backdrop."
        ),
    },
    {
        "id": "c04_queen_hutepi",
        "name": "Queen Hutepi (유령 여왕 후테피)",
        "role": "천 년을 기다린 나일강의 유령 여왕",
        "height_cm": 166,
        "wardrobe_note": "수많은 잔주름이 잡힌 흰색 고대 이집트 린넨 드레스, 반짝이는 황금 장신구, 은은히 비치는 반투명 유령 오라",
        "image": "assets/characters/c04_queen_hutepi.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical ancient Egyptian live-action cinema character turnaround sheet of Queen Hutepi, "
            "a regal serene ancient Egyptian Ghost-Queen in her late 20s with dignified gentle features, dark braided royal Egyptian wig with gold uraeus headband, "
            "wearing a long flowing white finely-pleated ancient Egyptian linen dress, glittering wide gold royal collar and gold bracelets, "
            "surrounded by a subtle luminous silvery-gold translucent ghostly shimmer. Front, 3/4 view, side profile, and close-up face portrait. Neutral dark-grey studio backdrop."
        ),
    },
    {
        "id": "c05_mummy_queen",
        "name": "Ancient Royal Mummy (황금 석관 속 미라)",
        "role": "Ch.8 진짜 매장실의 고대 이집트 여왕 미라",
        "height_cm": 165,
        "wardrobe_note": "세월이 흐른 고대 린넨 붕대, 정교한 황금 상감 목관(사르코파구스) — 박물관 고증 실사",
        "image": "assets/characters/c05_mummy_queen.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Museum-grade historical documentary cinema prop & figure reference sheet of an authentic ancient Egyptian royal mummy "
            "resting peacefully inside a gleaming carved gold-and-lapis wooden sarcophagus box, wrapped in aged tan ancient linen bandages with a carved gold royal scepter and rolled papyrus Book of the Dead scroll placed beside it. "
            "Top-down view, 3/4 angle, close-up of aged linen wrappings and gold sarcophagus craftsmanship. Dignified archaeological realism, NOT horror/gory. Neutral studio lighting."
        ),
    },
    {
        "id": "c06_funeral_mourners",
        "name": "Ancient Egyptian Funeral Procession (고대 이집트 장례 행렬)",
        "role": "Ch.2 피라미드로 향하는 사막 장례 행렬",
        "height_cm": 175,
        "wardrobe_note": "고대 이집트 흰 린넨 킬트·주름 로브, 검은 가발, 황금 상자를 실은 나무 썰매",
        "image": "assets/characters/c06_funeral_mourners.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical ancient Egyptian live-action cinema costume & cast reference sheet of Old/New Kingdom Egyptian funeral procession participants: "
            "priests and mourners wearing authentic white pleated linen kilts, draped white linen robes, dark shoulder-length wigs, leather sandals, "
            "pulling a heavy carved wooden ceremonial sled carrying a gleaming gold funerary box. Front, side, and group action reference views. Neutral studio backdrop."
        ),
    },
]

LINEUPS = [
    {
        "id": "lineup_mth03_cast",
        "name": "MTH 03 전 등장인물 상대 신장 비교 라인업 (cm)",
        "image": "assets/lineups/lineup_mth03_cast.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Full-body side-by-side live-action cast height comparison lineup standing straight on a neutral studio floor from tallest on left to shortest on right: "
            "(1) Ancient Egyptian Funeral Priest (175cm in white pleated linen kilt and dark wig), "
            "(2) Queen Hutepi the Ghost-Queen (166cm in long white finely-pleated Egyptian linen dress and gold jewelry with subtle translucent ghostly glow), "
            "(3) Jack (128cm 8-year-old boy with round glasses, olive-green t-shirt, jeans, sneakers, brown leather backpack), "
            "(4) Annie (120cm 7-year-old girl with blonde twin pigtails, coral-red t-shirt, blue jeans, sneakers), "
            "(5) Sleek Ancient Egyptian Black Cat wearing wide gold collar sitting gracefully beside Annie (32cm). Accurate real-world human scale."
        ),
    }
]

BACKGROUNDS = [
    {
        "id": "bg01_frog_creek_morning",
        "name": "프로그 크릭 아침 참나무 숲 & 나무집",
        "role": "Ch.1 · Ch.10 (아침 햇살 숲 · 바닥 해치 나무집)",
        "image": "assets/backgrounds/bg01_frog_creek_morning.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel architectural & environment reference sheet (2x2 grid on left 84%): "
            "Top-Left: Bright late-morning sunlit Frog Creek Pennsylvania oak woods footpath with dappled golden light; "
            "Top-Right: Tallest ancient oak tree with the rustic wooden Magic Tree House perched high in branches and rope ladder hanging strictly from the underside floor opening; "
            "Bottom-Left: Rustic wooden Magic Tree House interior with ONE open square side window, ONE square wooden FLOOR OPENING (trapdoor) for the rope ladder, glowing carved 'M' on floorboards, and old books; "
            "Bottom-Right: Close-up of an open ancient Egypt hardcover book with a green silk bookmark resting beside a gold 'M' medallion on wooden floorboards. EMPTY of people."
        ),
    },
    {
        "id": "bg02_egypt_desert_pyramid",
        "name": "고대 이집트 사막 · 대피라미드 · 나일강 야자수",
        "role": "Ch.1~3 · Ch.9 (야자수 나무집 · 사막 · 피라미드 외관)",
        "image": "assets/backgrounds/bg02_egypt_desert_pyramid.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical ancient Egypt environment reference sheet (2x2 grid on left 84%): "
            "Top-Left: Towering blinding-white polished limestone ancient Egyptian Great Pyramid rising against vivid blue morning sky over golden desert dunes; "
            "Top-Right: Grove of tall date-palm trees beside the sparkling blue Nile River with the rustic wooden Magic Tree House nestled high in a palm tree and rope ladder hanging strictly from its underside floor opening; "
            "Bottom-Left: Scorching sunlit desert sand path leading directly toward the massive dark triangular stone entrance of the Great Pyramid; "
            "Bottom-Right: Wide panoramic vista of ancient Nile riverbanks, lush reeds, palm groves, and distant pyramids. EMPTY of people."
        ),
    },
    {
        "id": "bg03_pyramid_entrance_passage",
        "name": "피라미드 내부 횃불 석조 통로 & 계단",
        "role": "Ch.3 · Ch.4 · Ch.9 (어두운 석조 복도 · 횃불 · 계단)",
        "image": "assets/backgrounds/bg03_pyramid_entrance_passage.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical ancient Egyptian pyramid interior passage reference sheet (2x2 grid on left 84%): "
            "Top-Left: Cool dark monumental limestone entrance tunnel inside the pyramid with blinding desert sunlight framing the doorway behind; "
            "Top-Right: Narrow ancient stone corridor lit by flickering wall-mounted resin torches casting long warm amber shadows across rough sandstone blocks; "
            "Bottom-Left: Steep ancient stone staircase descending deeper into mysterious shadowed chambers inside the pyramid; "
            "Bottom-Right: Mysterious stone archway and dust motes floating in torchlight beams. EMPTY of people."
        ),
    },
    {
        "id": "bg04_hieroglyph_chamber",
        "name": "상형문자 석실 (배 · 항아리 · 천 · 계단 4대 상형문자)",
        "role": "Ch.5 · Ch.6 (벽면 상형문자 해독 석실)",
        "image": "assets/backgrounds/bg04_hieroglyph_chamber.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel ancient Egyptian pyramid chamber reference sheet (2x2 grid on left 84%): "
            "Top-Left: Grand torchlit limestone chamber with deeply carved painted Egyptian hieroglyphs lining the towering stone walls; "
            "Top-Right: Clear close-up of the ancient sandstone wall showing four distinct carved Egyptian hieroglyph symbols in a row: a boat, a water pitcher/jug, a folded cloth, and a stepped stairway; "
            "Bottom-Left: Flickering warm amber torchlight reflecting off sandstone floor slabs and a gleaming gold Egyptian royal scepter resting on the stone; "
            "Bottom-Right: Wide chamber perspective showing dark arched doorways leading deeper into the pyramid. EMPTY of people."
        ),
    },
    {
        "id": "bg05_false_burial_room",
        "name": "가짜 매장실 & 사자의 서(Book of the Dead) 두루마리",
        "role": "Ch.7 (보물 방 · 황금 항아리 속 두루마리)",
        "image": "assets/backgrounds/bg05_false_burial_room.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel ancient Egyptian False Burial Chamber reference sheet (2x2 grid on left 84%): "
            "Top-Left: Cold drafty limestone treasure chamber packed with ancient Egyptian funerary goods: carved wooden model boat, gleaming gold plates, alabaster jars, painted wooden chests, and gilt chairs; "
            "Top-Right: Close-up of a tall hammered-gold Egyptian jug with an ancient rolled papyrus scroll (Book of the Dead) wrapped inside a folded linen cloth; "
            "Bottom-Left: Unrolled ancient papyrus scroll covered in crisp black and red Egyptian hieroglyphs and painted afterlife vignettes; "
            "Bottom-Right: Open stone doorway at the back of the treasure room radiating a cold mysterious draft and faint golden glow. EMPTY of people."
        ),
    },
    {
        "id": "bg06_true_burial_chamber",
        "name": "후테피 여왕의 진짜 매장실 (황금 석관)",
        "role": "Ch.7 · Ch.8 (황금 상자/석관이 빛나는 내실)",
        "image": "assets/backgrounds/bg06_true_burial_chamber.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel ancient Egyptian inner True Burial Chamber reference sheet (2x2 grid on left 84%): "
            "Top-Left: Silent sacred limestone burial chamber completely bare except for a long gleaming carved gold sarcophagus (box) resting on a stone dais in the center; "
            "Top-Right: Warm mystical golden light radiating softly from the intricately engraved gold coffin lid inside the shadowed stone room; "
            "Bottom-Left: Heavy carved stone walls covered in faded royal star-sky ceiling murals in deep lapis blue and gold; "
            "Bottom-Right: Low dramatic view of the heavy stone chamber doorway casting long cool blue shadows across the stone floor. EMPTY of people."
        ),
    },
    {
        "id": "bg07_afterlife_golden_boat",
        "name": "내세로 떠나는 황금빛 이집트 배 & 석조 탈출로",
        "role": "Ch.8 · Ch.9 (여왕의 영원한 안식 · 비밀 계단 탈출)",
        "image": "assets/backgrounds/bg07_afterlife_golden_boat.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel cinematic ancient Egypt finale reference sheet (2x2 grid on left 84%): "
            "Top-Left: Ethereal carved cedar-and-gold ancient Egyptian funerary boat gliding softly through luminous golden-white heavenly mist toward the Next Life; "
            "Top-Right: Secret hidden stone staircase inside the pyramid revealed behind a sliding limestone wall block; "
            "Bottom-Left: Blinding golden desert morning sunlight pouring into a dark stone exit tunnel leading back outside to the palms; "
            "Bottom-Right: Tranquil sunlit ancient Egyptian palm oasis beside the Nile with the Great Pyramid glowing golden in the distance. EMPTY of people."
        ),
    },
]


def main():
    with open(os.path.join(DATA_DIR, "characters.json"), "w", encoding="utf-8") as f:
        json.dump({"book": "MTH #3: Mummies in the Morning", "characters": CHARACTERS, "lineups": LINEUPS}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "backgrounds.json"), "w", encoding="utf-8") as f:
        json.dump({"book": "MTH #3: Mummies in the Morning", "backgrounds": BACKGROUNDS}, f, ensure_ascii=False, indent=2)

    bundle = {
        "title": "MTH #3: Mummies in the Morning — Independent Character & Background Consistency Bible",
        "subtitle": "완전 독립 신규 제작 14종 (캐릭터 6종 · 상대 신장 라인업 1종 · 핵심 배경 7종) · v2.0 35mm 실사 영화 고정",
        "characters": CHARACTERS,
        "lineups": LINEUPS,
        "backgrounds": BACKGROUNDS,
    }
    with open(os.path.join(DATA_DIR, "consistency_bundle.js"), "w", encoding="utf-8") as f:
        f.write("window.CONSISTENCY_DATA = " + json.dumps(bundle, ensure_ascii=False) + ";\n")

    all_sheets = (
        [{"sheet_id": c["id"], "out_rel": c["image"], "prompt": c["prompt"]} for c in CHARACTERS]
        + [{"sheet_id": l["id"], "out_rel": l["image"], "prompt": l["prompt"]} for l in LINEUPS]
        + [{"sheet_id": b["id"], "out_rel": b["image"], "prompt": b["prompt"]} for b in BACKGROUNDS]
    )
    os.makedirs(ASIDE_SESSION, exist_ok=True)
    staged = os.path.join(ASIDE_SESSION, "mth03_consistency_sheets.json")
    with open(staged, "w", encoding="utf-8") as f:
        json.dump({"sheets": all_sheets}, f, ensure_ascii=False, indent=2)
    print(f"Built MTH 03 consistency master: {len(all_sheets)} sheets staged to {staged}")


if __name__ == "__main__":
    main()
