# videorag-keyframe-lab

A compact lab for VideoRAG experiments with three practical modules:
- keyframe sampling for long videos
- simple multimodal embedding over frame tags
- top-k retrieval and answer grounding

## Motivation
Video understanding is becoming a key part of multimodal assistants. In practice, sending all video frames to a model is expensive and noisy. This repo demonstrates a low-cost baseline where we:
1. sample representative frames,
2. embed frame-level semantics,
3. retrieve relevant videos for question answering.

## Features
- Greedy keyframe selection by informativeness score
- Query/video embedding in a shared toy vector space
- Retrieval report with selected frame ids and confidence
- End-to-end demo script

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Run demo
```bash
python scripts/run_demo.py --query "How to replace a bike chain safely?"
```

## Layout
```text
src/videorag_keyframe_lab/
  keyframe.py
  encoding.py
  retrieval.py
  pipeline.py
data/video_catalog.json
scripts/run_demo.py
tests/test_pipeline.py
```

## License
MIT
