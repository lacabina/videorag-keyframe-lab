from typing import Dict, List

from .encoding import cosine, encode_text
from .keyframe import select_keyframes


def score_video(query: str, video: Dict, max_frames: int = 4) -> Dict:
    qvec = encode_text(query)
    selected = select_keyframes(video["frames"], max_frames=max_frames)

    frame_scores: List[tuple[str, float]] = []
    for frame in selected:
        fvec = encode_text(" ".join(frame.get("tags", [])))
        frame_scores.append((str(frame["frame_id"]), cosine(qvec, fvec)))

    score = max((s for _, s in frame_scores), default=0.0)
    return {
        "video_id": video["video_id"],
        "title": video["title"],
        "score": round(score, 4),
        "selected_frames": [fid for fid, _ in frame_scores],
    }


def retrieve(query: str, catalog: List[Dict], top_k: int = 3, max_frames: int = 4) -> List[Dict]:
    scored = [score_video(query, video, max_frames=max_frames) for video in catalog]
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]
