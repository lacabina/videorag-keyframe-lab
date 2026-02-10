from videorag_keyframe_lab.pipeline import VideoRAGPipeline


def test_pipeline_answer_contains_hits(tmp_path):
    catalog_file = tmp_path / "catalog.json"
    catalog_file.write_text(
        '[{"video_id":"v1","title":"Bike","frames":[{"frame_id":1,"info_score":0.9,"tags":["bike","chain"]}]}]'
    )

    pipeline = VideoRAGPipeline.from_json(catalog_file)
    result = pipeline.answer("bike chain replacement", top_k=1)

    assert result["top_videos"][0]["video_id"] == "v1"
    assert "Retrieved" in result["answer"]
