from typing import List, Dict


def select_keyframes(frames: List[Dict], max_frames: int = 4) -> List[Dict]:
    """Select top informative frames and keep temporal order."""
    if not frames:
        return []

    ranked = sorted(frames, key=lambda x: float(x.get("info_score", 0.0)), reverse=True)
    picked = ranked[:max_frames]
    picked.sort(key=lambda x: int(x["frame_id"]))
    return picked
