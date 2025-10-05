import argparse
import json
from pathlib import Path

from videorag_keyframe_lab.pipeline import VideoRAGPipeline


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", type=str, default="How to replace a bike chain safely?")
    parser.add_argument("--top_k", type=int, default=2)
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    pipeline = VideoRAGPipeline.from_json(repo_root / "data" / "video_catalog.json")
    result = pipeline.answer(args.query, top_k=args.top_k)
    print(json.dumps(result, indent=2))
