import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("human_writing", Path(__file__).resolve().parent / "human_writing.py")
hw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hw)


def test_self_test_passes():
    assert hw.self_test() == 0


def test_good_answer_is_clean():
    r = hw.check_text(hw.GOOD)
    assert r["ok"] and not r["errors"]


def test_em_dash_and_ai_words_fail():
    r = hw.check_text("Furthermore, this robust solution — a testament to our seamless workflow — delves into the realm.")
    assert not r["ok"]
    joined = " ".join(r["errors"])
    assert "em dash" in joined and "robust" in joined and "delves" in joined and "furthermore," in joined


def test_monotony_and_long_sentence_warn_without_failing():
    mono = "I pulled the report. I checked the totals. I fixed the formula. I sent the update. I logged the notes."
    r = hw.check_text(mono)
    assert r["ok"]
    assert any("nearly the same length" in w for w in r["warnings"])
    long_sent = "I " + "checked the numbers and " * 20 + "finished."
    r2 = hw.check_text(long_sent)
    assert any(">35" in w for w in r2["warnings"])
