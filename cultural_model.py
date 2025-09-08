from typing import Dict, Tuple

# Heuristic keyword banks tied to Chapter 4 patterns / hypotheses
KEYS = {
  'LTO_pos': ['warranty','year','annual','lifetime','total cost','investment','long-term','future-proof','payback'],
  'LTO_neg': ['now','today','instantly','flash sale','limited time','24 hours only','hurry','ends soon','cancel anytime'],
  'UAI_pos': ['certified','iso','warranty','return policy','returns','reviews','ratings','secure','ssl','specifications','detailed','comparison','independently tested','verified'],
  'UAI_neg': ['unclear','hidden fees','ambiguous','confusing'],
  'PDI_pos': ['vip','exclusive','elite','executive','distinguished','priority tier','status','platinum','gold tier'],
  'PDI_neg': ['fair for everyone','equal','same price for all','transparent for all','egalitarian'],
  'IDV_pos': ['personalized','for you','your offer','individual','profile-based','loyalty','member price'],
  'IDV_neg': ['group rate','for customers like you','everyone pays','for all customers','community'],
  'MAS_pos': ['best','beat the competition','win','performance','powerful','leading','guaranteed best price','dominate'],
  'MAS_neg': ['collaborative','balanced','caring','community','fair pricing','transparent'],
  'IVR_pos': ['enjoy','fun','delight','treat yourself','indulge','pleasure','love'],
  'IVR_neg': ['restrained','discipline','austere','utilitarian','practical','budget'],
}

def _score(txt: str, pos: list[str], neg: list[str]) -> float:
    t = txt.lower()
    p = sum(1 for w in pos if w in t)
    n = sum(1 for w in neg if w in t)
    raw = max(-6, min(6, p - n))
    import math
    return 1.0 / (1.0 + math.e ** (-raw/2.0))  # squash to 0..1

def dimension_scores(text: str) -> Dict[str, float]:
    return {
        'LTO': _score(text, KEYS['LTO_pos'], KEYS['LTO_neg']),
        'UAI': _score(text, KEYS['UAI_pos'], KEYS['UAI_neg']),
        'PDI': _score(text, KEYS['PDI_pos'], KEYS['PDI_neg']),
        'IDV': _score(text, KEYS['IDV_pos'], KEYS['IDV_neg']),
        'MAS': _score(text, KEYS['MAS_pos'], KEYS['MAS_neg']),
        'IVR': _score(text, KEYS['IVR_pos'], KEYS['IVR_neg']),
    }

# Directional targets (0..1) reflecting Chapter 4 patterns by market
TARGET: Dict[str, Dict[str, float]] = {
    'Germany':       {'LTO':0.85,'UAI':0.70,'PDI':0.25,'IDV':0.67,'MAS':0.66,'IVR':0.40},
    'France':        {'LTO':0.63,'UAI':0.90,'PDI':0.68,'IDV':0.71,'MAS':0.43,'IVR':0.48},
    'Spain':         {'LTO':0.48,'UAI':0.90,'PDI':0.57,'IDV':0.51,'MAS':0.42,'IVR':0.44},
    'Finland':       {'LTO':0.38,'UAI':0.59,'PDI':0.33,'IDV':0.63,'MAS':0.26,'IVR':0.57},
    'United States': {'LTO':0.26,'UAI':0.46,'PDI':0.40,'IDV':0.91,'MAS':0.62,'IVR':0.68},
}

def align_to_market(scores: Dict[str, float], market: str) -> Tuple[float, Dict[str, float]]:
    tgt = TARGET[market]
    gaps: Dict[str, float] = {}
    per_dim_align = []
    for d, s in scores.items():
        dist = abs(s - tgt[d])  # 0..1
        gaps[d] = tgt[d] - s    # positive => add more of that trait
        per_dim_align.append(1.0 - dist)
    overall = sum(per_dim_align)/len(per_dim_align)
    return overall, gaps

def narrative(scores: Dict[str, float], market: str) -> str:
    s = {k: round(v, 2) for k,v in scores.items()}
    if market == 'Germany':
        return (f"Germany: high LTO/UAI — emphasize investment framing and dense specifications/certifications. "
                f"Scores {s} indicate whether to add long-horizon value proof and returns/security detail.")
    if market == 'France':
        return (f"France: very high UAI with higher PDI tolerance — clarity and structured tiers can be legitimate if transparent. "
                f"Scores {s} suggest whether trust scaffolding and status cues are sufficient without exclusion.")
    if market == 'Spain':
        return (f"Spain: high UAI with relatively more collectivist lean — fairness, clarity, and group-relevant framing matter. "
                f"Scores {s} should show strong UAI with balanced IDV to avoid perceived inequality.")
    if market == 'Finland':
        return (f"Finland: low MAS and low PDI — avoid competitive/status tones; favor egalitarian, quality-first explanations. "
                f"Scores {s} should lean toward fairness and restrained claims.")
    if market == 'United States':
        return (f"United States: very high IDV with higher MAS/IVR — personalized offers and confident performance claims resonate. "
                f"Scores {s} indicate whether immediacy outshines long-horizon framing.")
    return f"Scores {s} for {market}."
