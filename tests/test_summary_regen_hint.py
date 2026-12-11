"""예측표 교체로 요약이 지워졌을 때 다시 만드는 안내 — DB 없이 도는 순수 함수 테스트."""

from batch.jobs.train_and_predict import summary_regen_hint


def test_요약을_지우지_않았으면_안내가_없다():
    assert summary_regen_hint({"written": True, "summaries_deleted": 0}) is None
    assert summary_regen_hint({"written": False}) is None


def test_요약을_지웠으면_건수와_재생성_명령을_알려_준다():
    hint = summary_regen_hint({"written": True, "summaries_deleted": 90})
    assert hint is not None
    assert "90건" in hint
    assert "batch.jobs.build_summary_cache" in hint
    assert "--write" in hint
