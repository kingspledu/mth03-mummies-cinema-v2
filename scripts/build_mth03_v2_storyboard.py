import json
import os
import re
from collections import Counter

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth03-mummies-cinema-v2'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_SESSION = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'

STYLE_BASE = (
    "Ultra-realistic 35mm Kodak live-action cinema film still, natural film grain, "
    "optical lens depth, authentic human skin and fabric textures, dramatic theatrical lighting, "
    "strictly NO anime, NO cartoon, NO illustration, NO CGI look, NO text or subtitles"
)

SHOTS = {
    "A1_worms_eye_extreme_low": {"cat": "A", "desc": "18mm anamorphic worm's-eye extreme low-angle shot from floor/sand level tilting sharply upward, foreground elements framing bottom edge, towering monumental scale"},
    "A2_gods_eye_top_down_90": {"cat": "A", "desc": "28mm 90-degree vertical top-down bird's-eye overhead shot looking straight down, dramatic geometric stone/floor/desert layout and shadows"},
    "A3_crane_diagonal_plunge": {"cat": "A", "desc": "35mm sweeping crane diagonal high-angle plunging shot looking down through foreground branches, stone arches, or wooden rafters into the scene"},
    "A4_deep_focus_3layer_wide": {"cat": "A", "desc": "24mm deep-focus 3-layer cinema wide shot with distinct blurred foreground framing element, sharp midground subject, and atmospheric distant pyramid/horizon"},
    "B1_diagonal_tracking_sprint": {"cat": "B", "desc": "35mm dynamic diagonal tracking shot with kinetic forward motion, kicking up desert dust or rushing along torchlit stone corridors"},
    "B2_dutch_tilt_20_suspense": {"cat": "B", "desc": "35mm intense 20-degree Dutch-tilt canted-angle suspense shot with sharp chiaroscuro torchlight shadows and dramatic off-kilter tension"},
    "B3_frame_within_frame_stealth": {"cat": "B", "desc": "50mm stealth frame-within-frame shot peering tightly through foreground stone doorway, palm fronds, wooden window frame, or ancient columns"},
    "B4_foreshortened_impact_24mm": {"cat": "B", "desc": "24mm dramatic wide-angle foreshortened perspective with outstretched hand, gold scepter, papyrus scroll, or stepping foot thrusting toward the lens"},
    "C1_first_person_pov": {"cat": "C", "desc": "35mm immersive first-person POV shot from child eye-level looking directly at the subject with subtle foreground shoulder/hand edge"},
    "C2_tight_ots_confrontation": {"cat": "C", "desc": "50mm tight over-the-shoulder shot past foreground character's blurred shoulder onto the facing subject's expressive reaction"},
    "C3_split_diopter_dual_focus": {"cat": "C", "desc": "35mm classic split-diopter dual-focus cinema shot keeping both the sharp close foreground face/prop and the sharp distant mystery simultaneously in focus"},
    "C4_reflection_water_glasses": {"cat": "C", "desc": "85mm intimate cinematic shot capturing dramatic torchlight, gold, or desert sun reflections across Jack's round glasses lenses or wide eyes"},
    "D1_extreme_macro_85mm": {"cat": "D", "desc": "85mm extreme macro close-up with razor-thin bokeh focusing tightly on expressive eyes, trembling hands, carved hieroglyphs, gold scepter, or papyrus scroll"},
    "D2_chiaroscuro_rimlight_silhouette": {"cat": "D", "desc": "50mm dramatic chiaroscuro rim-lit silhouette shot with glowing torchlight, desert sun, or ghostly golden-white backlight outlining the figures"},
    "D3_ground_level_footstep_rush": {"cat": "D", "desc": "35mm ultra-low ground-skimming 10cm shot tracking sneakers on stone slabs, desert sand, or sleek black cat paws stepping silently"},
    "D4_doorway_hatch_backlight": {"cat": "D", "desc": "35mm dramatic backlit frame through the square wooden floor opening, dark pyramid doorway, or stone tunnel exit casting strong theatrical beams"},
}

POOL_DIALOGUE = ["C2_tight_ots_confrontation", "D1_extreme_macro_85mm", "B3_frame_within_frame_stealth", "A4_deep_focus_3layer_wide", "C3_split_diopter_dual_focus", "D2_chiaroscuro_rimlight_silhouette", "B2_dutch_tilt_20_suspense", "A1_worms_eye_extreme_low", "C4_reflection_water_glasses"]
POOL_ACTION = ["B1_diagonal_tracking_sprint", "D3_ground_level_footstep_rush", "A1_worms_eye_extreme_low", "C1_first_person_pov", "B4_foreshortened_impact_24mm", "A2_gods_eye_top_down_90", "D2_chiaroscuro_rimlight_silhouette", "A3_crane_diagonal_plunge", "B2_dutch_tilt_20_suspense"]
POOL_SUSPENSE = ["B2_dutch_tilt_20_suspense", "C1_first_person_pov", "D4_doorway_hatch_backlight", "A3_crane_diagonal_plunge", "B3_frame_within_frame_stealth", "C3_split_diopter_dual_focus", "D1_extreme_macro_85mm", "A1_worms_eye_extreme_low", "D2_chiaroscuro_rimlight_silhouette"]
POOL_PROP = ["D1_extreme_macro_85mm", "C4_reflection_water_glasses", "A2_gods_eye_top_down_90", "B4_foreshortened_impact_24mm", "C1_first_person_pov", "D2_chiaroscuro_rimlight_silhouette", "A4_deep_focus_3layer_wide", "B3_frame_within_frame_stealth"]

JACK = "Jack (8-year-old boy, messy brown hair, round tortoiseshell glasses ON, olive-green cotton short-sleeve t-shirt, dark-blue jeans, sneakers, worn brown leather backpack)"
JACK_NO_GLASSES = "Jack (8-year-old boy, messy brown hair, round tortoiseshell glasses REMOVED and held out in his hand, olive-green cotton short-sleeve t-shirt, dark-blue jeans, sneakers, worn brown leather backpack)"
ANNIE = "Annie (7-year-old girl, bright blonde twin pigtails, warm coral-red casual cotton t-shirt, medium-blue jeans, clean sneakers)"
CAT = "sleek regal ancient Egyptian black cat (glossy jet-black fur, luminous golden-green eyes, wearing a wide hammered-gold ancient Egyptian royal collar)"
QUEEN = "Queen Hutepi the Ghost-Queen (ethereal translucent shimmering ancient Egyptian queen in a long white finely-pleated linen dress, glittering wide gold royal collar and bracelets, dark braided Egyptian wig with gold uraeus, luminous silvery-gold ghostly aura)"
MUMMY = "authentic ancient Egyptian royal mummy of Queen Hutepi resting peacefully inside an open gleaming gold-inlaid wooden sarcophagus box, aged tan linen wrappings (museum archaeological documentary realism, dignified, NOT gory)"
PROCESSION = "ancient Egyptian royal funeral procession (priests and mourners in white pleated linen kilts and dark wigs pulling a wooden ceremonial sled carrying a gleaming gold funerary box pulled by four horned oxen)"

TH_BLUEPRINT = (
    "SPATIAL BLUEPRINT: rustic wooden Magic Tree House interior with rough plank walls, "
    "ONE open square wooden window on the side wall, and ONE square wooden FLOOR OPENING (trapdoor hatch) in the wooden floorboards; "
    "the rope ladder connects EXCLUSIVELY through the square wooden FLOOR OPENING and NEVER hangs from the wall window"
)

BEATS = [
    # === CH.01: 1. Meow! (#001..#122) ===
    {"beat_id": "ch01_b01_woods_oak_climb", "range": (1, 44), "camera_side": "OUTDOOR",
     "static_set": "Bright late-morning sunlit Frog Creek Pennsylvania oak woods, golden sunbeams filtering through green leaves, tallest ancient oak tree with the rustic wooden Magic Tree House high in the branches and rope ladder hanging straight down from its underside floor opening",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Annie climbing eagerly up the rope ladder ahead, Jack standing below thinking before climbing up right behind her",
     "wardrobe": "Jack olive-green tee + jeans + brown backpack; Annie coral-red tee + jeans", "mood": "action"},
    {"beat_id": "ch01_b02_indoor_egypt_book", "range": (45, 98), "camera_side": "INDOOR",
     "static_set": f"Warm late-morning sunlight inside the rustic wooden Magic Tree House, stacks of old hardcover books on wooden floorboards, Jack opening an ancient Egypt hardcover book marked with a green silk bookmark showing painted pages of a pyramid. {TH_BLUEPRINT}. STRICTLY NO black cat yet",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack on left holding open the Egypt book with green silk bookmark, Annie on right pointing eagerly at the page",
     "wardrobe": "Jack olive-green tee + jeans; Annie coral-red tee + jeans", "mood": "dialogue"},
    {"beat_id": "ch01_b03_indoor_cat_window_spin", "range": (99, 122), "camera_side": "INDOOR",
     "static_set": f"Rustic wooden Magic Tree House interior — sleek ancient Egyptian black cat wearing a wide hammered-gold collar perched on the oak branch right outside the open square window staring intensely as the wind rises and the tree house begins spinning rapidly into blinding golden light. {TH_BLUEPRINT}",
     "chars": [JACK, ANNIE, CAT], "absent": ["queen", "mummy", "procession"],
     "eyeline": "Jack and Annie on left staring wide-eyed toward the sleek black cat with wide gold collar at the right window before bracing as the room spins",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee; sleek black cat with wide gold collar", "mood": "suspense"},

    # === CH.02: 2. Oh, Man. Mummies! (#123..#224) ===
    {"beat_id": "ch02_b01_window_egypt_procession", "range": (123, 166), "camera_side": "WINDOW_POV_OUT",
     "static_set": "High-angle sunlit view from the wooden Magic Tree House perched in a tall date-palm tree overlooking the scorching golden Egyptian desert, towering white limestone Great Pyramid in the distance, where the sleek black cat darts toward a distant ancient Egyptian funeral procession of four horned oxen pulling a wooden sled with a gleaming gold box",
     "chars": [JACK, ANNIE, CAT, PROCESSION], "absent": ["queen", "mummy"],
     "eyeline": "Jack and Annie leaning out the wooden window looking far out across the sunlit desert toward the distant procession and pyramid",
     "wardrobe": "Jack olive-green tee + notebook; Annie coral-red tee", "mood": "suspense"},
    {"beat_id": "ch02_b02_climb_down_mirage", "range": (167, 214), "camera_side": "OUTDOOR",
     "static_set": "Blindingly bright sunlit Egyptian desert sand beneath the tall date-palm tree holding the Magic Tree House (rope ladder hanging from underside floor opening) looking out toward the towering limestone Great Pyramid — the funeral procession has COMPLETELY VANISHED into empty shimmering heat waves! STRICTLY ONLY Jack and Annie, NO procession and NO cat",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Annie and Jack standing on hot desert sand squinting in bewilderment toward the empty shimmering desert in front of the Great Pyramid",
     "wardrobe": "Jack olive-green tee + jeans + backpack; Annie coral-red tee + jeans", "mood": "dialogue"},
    {"beat_id": "ch02_b03_cat_pyramid_hole", "range": (215, 224), "camera_side": "OUTDOOR",
     "static_set": "Base of the towering sunlit limestone Great Pyramid in the Egyptian desert, giant weathered stone blocks rising overhead as the sleek black cat wearing a wide gold collar slinks along the stone base, rounds a corner, and slips into a dark stone opening in the pyramid wall",
     "chars": [JACK, ANNIE, CAT], "absent": ["queen", "mummy", "procession"],
     "eyeline": "Sleek black cat bounding right into the dark stone pyramid entrance while Jack and Annie dash across hot sand right behind",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee; black cat with wide gold collar", "mood": "action"},

    # === CH.03: 3. It’s Alive! (#225..#285) ===
    {"beat_id": "ch03_b01_enter_torchlit_hallway", "range": (225, 278), "camera_side": "INDOOR",
     "static_set": "Cool dark monumental limestone corridor inside the ancient Egyptian pyramid, rough stone floor slanting upward, flickering resin wall torches casting long warm amber shadows — the black cat is GONE. Jack holds his open Egypt book below a flickering wall torch studying the pyramid diagram. STRICTLY ONLY Jack and Annie inside, NO cat, NO queen, NO mummy",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack on left holding open book under flickering wall torch, Annie on right walking cautiously deeper up the slanting stone hallway",
     "wardrobe": "Jack olive-green tee + jeans + backpack; Annie coral-red tee + jeans", "mood": "suspense"},
    {"beat_id": "ch03_b02_ghost_shadow_fright", "range": (279, 285), "camera_side": "INDOOR",
     "static_set": "Dim torchlit ancient stone pyramid corridor as a strange eerie white-robed glowing shadowy silhouette glides silently across the far end of the flickering torchlit hall startling Jack and Annie",
     "chars": [JACK, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Jack and Annie freezing in wide-eyed shock on left as a faint luminous white-robed figure glides across the dark shadowed archway ahead on right",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee; distant glowing white linen silhouette", "mood": "suspense"},

    # === CH.04: 4. Back from the Dead (#286..#363) ===
    {"beat_id": "ch04_b01_find_gold_scepter", "range": (286, 343), "camera_side": "INDOOR",
     "static_set": "Torchlit limestone corridor inside the ancient Egyptian pyramid — the shadowy figure has vanished into the dark shadows — Annie picks up a gleaming carved solid-gold Egyptian royal scepter from the stone floor while Jack checks his Egypt book by torchlight. STRICTLY ONLY Jack and Annie, NO queen, NO mummy",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Annie on right proudly holding up the gleaming gold royal scepter, Jack on left examining it and consulting his open Egypt book",
     "wardrobe": "Jack olive-green tee + backpack; Annie coral-red tee holding gold royal scepter", "mood": "prop"},
    {"beat_id": "ch04_b02_queen_hand_passthrough", "range": (344, 363), "camera_side": "INDOOR",
     "static_set": "Cold drafty torchlit limestone chamber inside the pyramid where the serene translucent Ghost-Queen Hutepi appears in her finely-pleated white linen gown and glittering gold jewelry — as Jack holds out the gold scepter, it passes straight THROUGH her translucent shimmering ghostly hand!",
     "chars": [JACK, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Jack on left extending the gold scepter right through the translucent outstretched hand of shimmering Ghost-Queen Hutepi on right, Annie gasping beside him",
     "wardrobe": "Jack olive-green tee holding gold scepter; Annie coral-red tee; translucent white-pleated Ghost-Queen Hutepi", "mood": "suspense"},

    # === CH.05: 5. The Ghost-Queen (#364..#426) ===
    {"beat_id": "ch05_b01_hutepi_story", "range": (364, 408), "camera_side": "INDOOR",
     "static_set": "Torchlit ancient Egyptian limestone chamber with deeply carved hieroglyphs lining the sandstone wall behind them, translucent luminous Ghost-Queen Hutepi speaking with regal sorrow and pointing toward the carved wall hieroglyphs",
     "chars": [JACK, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Luminous Ghost-Queen Hutepi on right gesturing gracefully toward the carved sandstone wall, Jack and Annie listening in awe on left",
     "wardrobe": "Jack olive-green tee + glasses ON + gold scepter; Annie coral-red tee", "mood": "dialogue"},
    {"beat_id": "ch05_b02_jack_lends_glasses", "range": (409, 423), "camera_side": "INDOOR",
     "static_set": "Torchlit ancient Egyptian limestone hieroglyph chamber — Jack takes his round tortoiseshell glasses OFF his nose and holds them out gently toward the smiling translucent Ghost-Queen Hutepi, who softly explains she cannot wear solid glasses",
     "chars": [JACK_NO_GLASSES, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Jack on left (WITHOUT glasses on face, holding round glasses out in hand) facing smiling translucent Ghost-Queen Hutepi on right",
     "wardrobe": "Jack GLASSES OFF held in hand; Annie coral-red tee; Ghost-Queen Hutepi", "mood": "prop"},
    {"beat_id": "ch05_b03_glasses_back_on_wall", "range": (424, 426), "camera_side": "INDOOR",
     "static_set": "Torchlit sandstone pyramid wall covered in four deeply carved ancient Egyptian hieroglyphs (stairs, boat, jug, folded cloth) as Jack slips his round glasses BACK ON and steps close to inspect the carved stone",
     "chars": [JACK, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Jack putting round glasses back on and stepping right toward the carved hieroglyph wall, Annie and glowing Ghost-Queen beside him",
     "wardrobe": "Jack round glasses BACK ON", "mood": "prop"},

    # === CH.06: 6. The Writing on the Wall (#427..#501) ===
    {"beat_id": "ch06_b01_decode_4_hieroglyphs", "range": (427, 496), "camera_side": "INDOOR",
     "static_set": "Torchlit ancient Egyptian sandstone chamber wall displaying four crisp carved stone hieroglyphs in a row (STAIRS, BOAT, JUG, FOLDED CLOTH); Jack squinting closely, pointing, and sketching the four symbols in his spiral notebook while Annie and translucent Ghost-Queen Hutepi decode each picture together",
     "chars": [JACK, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Jack on left sketching the 4 carved wall hieroglyphs in his notebook, Annie beside him pointing, translucent Ghost-Queen Hutepi on right nodding with growing joy",
     "wardrobe": "Jack olive-green tee + glasses ON + notebook & pencil; Annie coral-red tee; Ghost-Queen Hutepi", "mood": "dialogue"},
    {"beat_id": "ch06_b02_queen_floats_away", "range": (497, 501), "camera_side": "INDOOR",
     "static_set": "Torchlit sandstone hieroglyph chamber opening onto a dark arched stone corridor as translucent shimmering Ghost-Queen Hutepi smiles radiantly and floats silently away down the shadowed passage beckoning Jack and Annie to follow",
     "chars": [JACK, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Luminous Ghost-Queen floating gracefully right down the torchlit stone corridor while Jack and Annie prepare to follow from left",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee; glowing Ghost-Queen", "mood": "suspense"},

    # === CH.07: 7. The Scroll (#502..#594) ===
    {"beat_id": "ch07_b01_stairs_through_door", "range": (502, 511), "camera_side": "INDOOR",
     "static_set": "Steep ancient torchlit limestone stairs inside the pyramid leading up to a heavy ancient wooden door — translucent Ghost-Queen Hutepi floats effortlessly straight THROUGH the closed wooden door while Jack and Annie climb the stone stairs and push the heavy door open",
     "chars": [JACK, ANNIE, QUEEN], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Ghost-Queen gliding straight through the heavy wooden door at top of stairs while Jack and Annie climb up behind her",
     "wardrobe": "Jack olive-green tee + backpack; Annie coral-red tee", "mood": "action"},
    {"beat_id": "ch07_b02_boat_room_find_scroll", "range": (512, 553), "camera_side": "INDOOR",
     "static_set": "Cold drafty torchlit ancient Egyptian False Burial Chamber (Boat Room) — Ghost-Queen Hutepi is GONE — filled with a small carved wooden funerary boat packed with golden plates, painted chests, and a clay jug from which Jack pulls out a folded linen cloth wrapped around an ancient hieroglyph-covered papyrus scroll (The Book of the Dead). STRICTLY ONLY Jack and Annie, NO queen, NO mummy",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack on left lifting the clay jug and unrolling the ancient papyrus scroll beside the wooden funerary boat, Annie leaning in excitedly on right",
     "wardrobe": "Jack olive-green tee + backpack; Annie coral-red tee; clay jug, folded linen cloth, ancient papyrus scroll", "mood": "prop"},
    {"beat_id": "ch07_b03_creaking_door_gold_box", "range": (554, 594), "camera_side": "INDOOR",
     "static_set": "Inner sacred True Burial Chamber beyond a newly creaked-open stone doorway — completely bare silent stone room except for a long gleaming carved GOLD SARCOPHAGUS BOX glowing mysteriously in the center. Ghost-Queen is NOT visible — Jack and Annie tiptoe across to peer inside the glowing gold box",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack and Annie stepping cautiously left-to-right through the open doorway toward the softly glowing carved gold sarcophagus box",
     "wardrobe": "Jack olive-green tee + backpack (holding scroll); Annie coral-red tee", "mood": "suspense"},

    # === CH.08: 8. The Mummy (#595..#710) ===
    {"beat_id": "ch08_b01_discover_mummy_annie_flees", "range": (595, 630), "camera_side": "INDOOR",
     "static_set": "Dim sacred True Burial Chamber inside the pyramid, peering into the open gleaming gold sarcophagus revealing the authentic ancient linen-wrapped royal mummy of Queen Hutepi (dignified archaeological museum realism) while Jack checks his Egypt book and frightened Annie backs toward the doorway and dashes out",
     "chars": [JACK, ANNIE, MUMMY], "absent": ["cat", "queen", "procession"],
     "eyeline": "Jack leaning cautiously over the open gold sarcophagus on left studying the aged linen-wrapped mummy, Annie retreating toward the doorway on right",
     "wardrobe": "Jack olive-green tee + Egypt book; Annie coral-red tee", "mood": "suspense"},
    {"beat_id": "ch08_b02_jack_places_scroll_scepter", "range": (631, 640), "camera_side": "INDOOR",
     "static_set": "Quiet sacred True Burial Chamber — Annie has ALREADY fled — ONLY Jack remains beside the open gold sarcophagus gently placing the ancient rolled papyrus Book of the Dead scroll and the gleaming gold scepter beside the peaceful resting mummy as a soft golden calm fills the room. STRICTLY ONLY Jack and the resting mummy",
     "chars": [JACK, MUMMY], "absent": ["Annie", "cat", "queen", "procession"],
     "eyeline": "Jack leaning tenderly over the gleaming gold sarcophagus placing the papyrus scroll and gold scepter gently inside",
     "wardrobe": "Jack olive-green tee + backpack; papyrus scroll & gold scepter", "mood": "prop"},
    {"beat_id": "ch08_b03_jack_searches_hallway_alone", "range": (641, 691), "camera_side": "INDOOR",
     "static_set": "Shadowy torchlit limestone stairs, empty Boat Room, and identical twin torchlit stone hallways inside the pyramid — ONLY Jack rushing alone down the stairs, realizing there is a second identical open door next to the first, and descending into a torchlit false passage searching frantically for Annie. STRICTLY ONLY Jack",
     "chars": [JACK], "absent": ["Annie", "cat", "queen", "mummy", "procession"],
     "eyeline": "Jack hurrying alone down torchlit stone stairs and peering nervously down the long flickering false passage",
     "wardrobe": "Jack olive-green tee + jeans + brown backpack", "mood": "action"},
    {"beat_id": "ch08_b04_reunited_torches_out", "range": (692, 710), "camera_side": "INDOOR",
     "static_set": "Torchlit stone false passage inside the pyramid as Annie sprints back into view reuniting with Jack — they whirl around to look up the stone stairs in horror as the heavy wooden door slowly creaks SHUT and EVERY wall torch flickers out into darkness!",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack and Annie reunited at the bottom of the stone stairs staring up in horror as the wooden door slams shut and wall torches extinguish",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee", "mood": "suspense"},

    # === CH.09: 9. Follow the Leader (#711..#830) ===
    {"beat_id": "ch09_b01_pitch_dark_trapped", "range": (711, 761), "camera_side": "INDOOR",
     "static_set": "Near-pitch-black stone false passage inside the pyramid illuminated only by the faintest moody deep-indigo cinematic rim-light so silhouettes and rough stone blocks are barely discernible — Jack and Annie pressing desperately against the locked heavy wooden door and feeling their way hand-over-hand along cold stone walls in total darkness. STRICTLY NO cat yet",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack and Annie holding hands in the near-pitch-black stone passage feeling along rough stone walls with wide anxious eyes",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee", "mood": "suspense"},
    {"beat_id": "ch09_b02_follow_cat_meow_to_light", "range": (762, 778), "camera_side": "INDOOR",
     "static_set": "Dark winding stone tunnel inside the pyramid where the sleek black cat's glowing golden-green eyes and wide gold collar glint ahead in the gloom, guiding Jack and Annie step-by-step until a blazing bright doorway of golden desert sunlight appears at the end of the tunnel!",
     "chars": [JACK, ANNIE, CAT], "absent": ["queen", "mummy", "procession"],
     "eyeline": "Sleek black cat leading ahead right toward the blazing sunlit tunnel exit while Jack and Annie stumble eagerly behind from left",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee; black cat with wide gold collar", "mood": "action"},
    {"beat_id": "ch09_b03_desert_cat_vanish_walk_palms", "range": (779, 805), "camera_side": "OUTDOOR",
     "static_set": "Blinding sunlit golden Egyptian desert outside the Great Pyramid — the sleek black cat bounds gracefully away and disappears into shimmering heat waves while Jack and Annie trudge across the hot desert sand toward the distant date-palm grove and climb the rope ladder up into the Magic Tree House",
     "chars": [JACK, ANNIE, CAT], "absent": ["queen", "mummy", "procession"],
     "eyeline": "Jack and Annie squinting in bright desert sun waving toward the bounding black cat before walking toward the palm tree house",
     "wardrobe": "Jack olive-green tee + backpack; Annie coral-red tee", "mood": "action"},
    {"beat_id": "ch09_b04_window_golden_boat_spin_home", "range": (806, 830), "camera_side": "INDOOR",
     "static_set": f"Sunlit interior of the rustic wooden Magic Tree House perched in the Egyptian palm tree — looking out the open side window, a luminous golden wooden Egyptian funerary boat glides magically across shimmering desert heat-mist beside the Great Pyramid carrying Queen Hutepi to the Next Life — then Jack points to the Pennsylvania book and the tree house spins home! {TH_BLUEPRINT}",
     "chars": [JACK, ANNIE], "absent": ["cat", "mummy", "procession"],
     "eyeline": "Jack and Annie peering in wonder out the open side window toward the distant shimmering golden funerary boat before pointing at the Pennsylvania book",
     "wardrobe": "Jack olive-green tee; Annie coral-red tee", "mood": "suspense"},

    # === CH.10: 10. Another Clue (#831..#913) ===
    {"beat_id": "ch10_b01_indoor_frog_creek_m_clue", "range": (831, 888), "camera_side": "INDOOR",
     "static_set": f"Peaceful late-morning golden sunlight streaming through green oak leaves into the rustic wooden Magic Tree House back in Frog Creek Pennsylvania — Jack and Annie catching the sunlight just right across the wooden floorboards revealing the shimmering carved letter 'M' glowing brightly beside the books. {TH_BLUEPRINT}",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack and Annie kneeling on the cool wooden floorboards staring in amazed discovery at the shimmering carved 'M' catching morning sunlight",
     "wardrobe": "Jack olive-green tee + jeans + backpack; Annie coral-red tee + jeans", "mood": "prop"},
    {"beat_id": "ch10_b02_outdoor_woods_home_lunch", "range": (889, 913), "camera_side": "OUTDOOR",
     "static_set": "Bright sunlit late-morning Frog Creek Pennsylvania oak woods beneath the tall oak tree — Jack calling out to the quiet rustling bushes promising to return the medallion and bookmark, then Jack and Annie sprinting joyfully along the dappled woodland path toward home",
     "chars": [JACK, ANNIE], "absent": ["cat", "queen", "mummy", "procession"],
     "eyeline": "Jack and Annie standing below the oak calling out into the sunlit woods, then running happily left-to-right out of the trees toward home",
     "wardrobe": "Jack olive-green tee + jeans + brown backpack; Annie coral-red tee + jeans", "mood": "action"},
]

SANITIZE_RULES = {
    "cat": [
        (r"\bblack cat\b", "mysterious shadow mentioned in words"),
        (r"\bcat\b", "mysterious feline mentioned in words"),
    ],
    "queen": [
        (r"\bghost-queen\b", "unseen royal spirit spoken of"),
        (r"\bQueen Hutepi\b", "the ancient royal figure spoken of"),
        (r"\bHutepi\b", "the ancient royal figure spoken of"),
        (r"\bqueens?\b", "ancient royal ruler spoken of"),
        (r"\bghosts?\b", "unseen eerie presence spoken of"),
    ],
    "mummy": [
        (r"\bmummies\b", "ancient royal relics mentioned in words"),
        (r"\bmummy\b", "ancient royal relic mentioned in words"),
    ],
    "procession": [
        (r"\bparade\b", "vanished desert mirage spoken of"),
        (r"\bprocession\b", "vanished desert mirage spoken of"),
    ],
}


def sanitize_action(text, absent_list):
    s = text.strip()
    for entity in absent_list:
        for pat, rep in SANITIZE_RULES.get(entity, []):
            s = re.sub(pat, rep, s, flags=re.IGNORECASE)
    return s


def pick_shot(mood, text, prev_shot, prev_cat, shot_counts):
    t = text.lower()
    if any(k in t for k in ["book", "scepter", "scroll", "hieroglyph", "medallion", "bookmark", "letter m", "glasses", "notebook", "jug", "cloth", "gold box"]):
        pool = POOL_PROP
    elif mood == "action" or any(k in t for k in ["ran", "run", "climb", "dash", "rush", "push", "spin", "stepped", "bound", "follow", "crawl"]):
        pool = POOL_ACTION
    elif mood == "suspense" or any(k in t for k in ["whisper", "dark", "shadow", "ghost", "mummy", "torch", "creak", "trapped", "silent", "meow", "glow"]):
        pool = POOL_SUSPENSE
    else:
        pool = POOL_DIALOGUE

    candidates = [s for s in pool if s != prev_shot and SHOTS[s]["cat"] != prev_cat]
    if not candidates:
        candidates = [s for s in SHOTS.keys() if s != prev_shot and SHOTS[s]["cat"] != prev_cat]
    candidates.sort(key=lambda s: (shot_counts[s], (pool.index(s) if s in pool else 99)))
    return candidates[0]


def build():
    bundle_path = os.path.join(DATA_DIR, 'reader_bundle.js')
    with open(bundle_path, 'r', encoding='utf-8') as f:
        raw_js = f.read()
    m = re.search(r'window\.READER_DATA\s*=\s*(\{.*\})\s*;?\s*$', raw_js, re.S)
    bundle = json.loads(m.group(1))
    flat_scenes = bundle['scenes']
    total = len(flat_scenes)
    assert total == 913, f"Expected 913 clean scenes, got {total}"

    beat_by_idx = {}
    for b in BEATS:
        lo, hi = b['range']
        for idx in range(lo, hi + 1):
            assert idx not in beat_by_idx, f"Overlap at #{idx}"
            beat_by_idx[idx] = b
    assert len(beat_by_idx) == total, f"Coverage mismatch: {len(beat_by_idx)} vs {total}"

    scenes_out = []
    prev_shot, prev_cat = None, None
    shot_counts = Counter()

    for idx_1, sc in enumerate(flat_scenes, start=1):
        beat = beat_by_idx[idx_1]
        shot_id = pick_shot(beat['mood'], sc['text'], prev_shot, prev_cat, shot_counts)
        shot_info = SHOTS[shot_id]
        shot_counts[shot_id] += 1
        prev_shot, prev_cat = shot_id, shot_info['cat']

        clean_action = sanitize_action(sc['text'], beat['absent'])
        sc['index'] = idx_1
        sc['beat_id'] = beat['beat_id']
        sc['camera_side'] = beat['camera_side']
        sc['camera_angle'] = shot_id
        sc['image'] = f"assets/scenes/{sc['scene_id']}.jpg"

        ch_num = int(sc['book_page'])
        scenes_out.append({
            "index": idx_1,
            "scene_id": sc['scene_id'],
            "chapter_id": f"ch{ch_num:02d}",
            "chapter_title": sc['chapter'],
            "book_page": sc['orig_page'],
            "text": sc['text'],
            "beat_id": beat['beat_id'],
            "camera_side": beat['camera_side'],
            "static_set": beat['static_set'],
            "on_stage_characters": beat['chars'],
            "absent_guard": beat['absent'],
            "wardrobe_and_prop_state": beat['wardrobe'],
            "eyeline_and_direction": beat['eyeline'],
            "camera_angle": shot_id,
            "camera_category": shot_info['cat'],
            "camera_desc": shot_info['desc'],
            "single_beat_action": clean_action,
        })

    sheets = []
    sheet_num = 0
    for b in BEATS:
        lo, hi = b['range']
        beat_scenes = [scenes_out[i - 1] for i in range(lo, hi + 1)]
        for cs in range(0, len(beat_scenes), 6):
            chunk = beat_scenes[cs : cs + 6]
            sheet_num += 1
            sid = f"sheet_{sheet_num:03d}"
            padded = list(chunk)
            while len(padded) < 6:
                padded.append(chunk[-1])

            panel_lines = []
            for p_i, p_sc in enumerate(padded, start=1):
                row_lbl = "Top" if p_i <= 3 else "Bottom"
                col_lbl = ["Left", "Center", "Right"][(p_i - 1) % 3]
                panel_lines.append(
                    f"Panel {p_i} ({row_lbl}-{col_lbl}): [{p_sc['camera_angle']}] {p_sc['camera_desc']}. "
                    f"Single-beat moment: \"{p_sc['single_beat_action']}\""
                )

            absent_clause = (
                f"STRICTLY ONLY [{', '.join(c.split('(')[0].strip() for c in b['chars']) or 'EMPTY LANDSCAPE'}] — "
                f"ABSOLUTE ZERO [{', '.join(b['absent'])}] ANYWHERE in any panel."
            )
            prompt = (
                "Create a crisp 16:9 horizontal film storyboard contact sheet divided strictly as follows: "
                "LEFT 84% contains a neat 3-column × 2-row grid of 6 equal 1:1 square cinematic panels separated by thin pure-white (#FFFFFF) 6px borders; "
                "RIGHT 16% of the entire 16:9 canvas is a COMPLETELY EMPTY pure solid white (#FFFFFF) blank margin for watermark isolation (NO art, NO text, NO borders in the right 16%).\n"
                f"STYLE: {STYLE_BASE}.\n"
                f"BEAT CONTINUITY ({b['beat_id']} | {b['camera_side']}): {b['static_set']}.\n"
                f"ON-STAGE CHARACTERS & WARDROBE: {('; '.join(b['chars']) if b['chars'] else 'NONE')}. {b['wardrobe']}.\n"
                f"EYELINE & 180-DEGREE RULE: {b['eyeline']}.\n"
                f"ABSENT GUARD: {absent_clause}\n"
                + "\n".join(panel_lines)
            )
            sheets.append({
                "sheet_id": sid,
                "beat_id": b['beat_id'],
                "camera_side": b['camera_side'],
                "chapter_id": chunk[0]['chapter_id'],
                "scene_ids": [x['scene_id'] for x in chunk],
                "scene_indices": [x['index'] for x in chunk],
                "real_panel_count": len(chunk),
                "prompt": prompt,
            })

    # === 7 AUTOMATED PRE-RENDER QA GATES ===
    print("=== RUNNING 7 AUTOMATED PRE-RENDER QA GATES (MTH #3) ===")
    ui_bad = [s['scene_id'] for s in scenes_out if re.search(r"[가-힣]|CHAPTERS|THE READING ROOM", s['text'])]
    assert len(ui_bad) == 0, f"Gate 1 FAILED: {ui_bad}"
    print(f"[PASS] Gate 1 (UI Cleanliness): 0 UI junk across {total} scenes")

    spoiler_bad = [b['beat_id'] for b in BEATS if ("mummy" in b['absent'] and "linen-wrapped royal mummy" in b['static_set'].lower())]
    assert len(spoiler_bad) == 0, f"Gate 2 FAILED: {spoiler_bad}"
    print(f"[PASS] Gate 2 (Static Set Spoiler-Free): 0 spoilers across {len(BEATS)} beats")

    leak_bad = []
    for s in scenes_out:
        al = s['single_beat_action'].lower()
        for ab in s['absent_guard']:
            if ab in ("cat", "queen", "mummy", "procession"):
                tok = ab.lower()
                if re.search(rf"\b{re.escape(tok)}\b", al):
                    leak_bad.append((s['scene_id'], ab, s['single_beat_action']))
    assert len(leak_bad) == 0, f"Gate 3 FAILED: {leak_bad[:5]}"
    print(f"[PASS] Gate 3 (Absent Character Guard): 0 absent-entity leaks")

    ladder_bad = [sh['sheet_id'] for sh in sheets if "hanging from the window" in sh['prompt'].lower()]
    assert len(ladder_bad) == 0, f"Gate 4 FAILED: {ladder_bad}"
    print(f"[PASS] Gate 4 (Spatial Blueprint): 100% floor-opening ladder compliance")

    dup_shot = sum(1 for i in range(1, total) if scenes_out[i]['camera_angle'] == scenes_out[i - 1]['camera_angle'])
    dup_cat = sum(1 for i in range(1, total) if scenes_out[i]['camera_category'] == scenes_out[i - 1]['camera_category'])
    assert dup_shot == 0 and dup_cat == 0, f"Gate 5 FAILED: dup_shot={dup_shot}, dup_cat={dup_cat}"
    print(f"[PASS] Gate 5 (16-Shot Rhythm): 0 consecutive duplicate shots, 0 consecutive duplicate categories")

    mixed = [sh['sheet_id'] for sh in sheets if len({scenes_out[i - 1]['beat_id'] for i in sh['scene_indices']}) != 1]
    assert len(mixed) == 0, f"Gate 6 FAILED: {mixed}"
    print(f"[PASS] Gate 6 (Beat-Pure 3x2 Packing): {len(sheets)} sheets, 100% single-beat pure")

    assert len(shot_counts) == 16, f"Gate 7 FAILED: {len(shot_counts)}/16 shots"
    cat_counts = Counter(SHOTS[s['camera_angle']]['cat'] for s in scenes_out)
    print(f"[PASS] Gate 7 (16-Shot Balance): all 16/16 shots active | Categories: {dict(sorted(cat_counts.items()))}")

    with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
        json.dump({"version": "v2.0-mth03-beat-pure", "total_scenes": total, "total_beats": len(BEATS), "total_sheets": len(sheets), "scenes": scenes_out}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, 'scene_sheets_3x2.json'), 'w', encoding='utf-8') as f:
        json.dump({"version": "v2.0-mth03-beat-pure", "total_sheets": len(sheets), "total_scenes": total, "sheets": sheets}, f, ensure_ascii=False, indent=2)
    with open(bundle_path, 'w', encoding='utf-8') as f:
        f.write('window.READER_DATA = ' + json.dumps(bundle, ensure_ascii=False) + ';\n')

    staged = os.path.join(ASIDE_SESSION, 'mth03_scenes_3x2.json')
    with open(staged, 'w', encoding='utf-8') as f:
        json.dump({"sheets": sheets}, f, ensure_ascii=False)
    print(f"\nALL 7 QA GATES PASSED! {total} scenes -> {len(sheets)} Beat-Pure 3x2 sheets staged to {staged}")


if __name__ == '__main__':
    build()
