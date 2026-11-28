"""'How Ancient Humans Survived Without Toilet Paper' v2 - PILOT: the first minute (0:00-1:03).
Cut times sit on the narration's word timestamps (audio/tp/voice_master_words.json)."""
from .sec_a import *
from .sec_b import *

END = 63.0
CUTS = [
    (0.00, s_hand_pat), (1.30, s_face_snap), (2.32, s_search), (4.08, s_telescope), (5.80, s_wall_burst),
    (7.82, s_name_tag), (9.54, s_news_lean), (11.52, s_queue), (14.56, s_pedestal), (15.88, s_sliver),
    (17.90, s_reach_cave), (19.10, s_reach_rome), (20.18, s_reach_knight), (21.24, s_nobody), (22.60, s_zero),
    (23.66, s_group_photo), (25.92, s_title), (28.44, s_scheme), (30.70, s_flush_pull), (31.64, s_vortex),
    (33.26, s_landing), (35.02, s_level1), (36.80, s_no_paper), (37.74, s_no_plumbing), (38.80, s_no_doors),
    (40.04, s_bad_news), (41.66, s_dig), (45.50, s_crumble), (48.74, s_grab), (52.90, s_r_leaf), (53.60, s_r_grass),
    (54.42, s_r_moss), (55.20, s_r_stone), (56.28, s_r_stream), (57.16, s_winter), (60.76, s_wet_wipe),
]
SHOTS = [(t, CUTS[i + 1][0] if i + 1 < len(CUTS) else END, fn) for i, (t, fn) in enumerate(CUTS)]
