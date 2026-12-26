import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from matcher.data_gen import generate, main


def test_same_seed_gives_same_data():
    assert generate(42) == generate(42)


def test_files_are_byte_identical():
    folder = ROOT / "data" / "synthetic"
    main()
    first = [p.read_bytes() for p in sorted(folder.glob("*.jsonl"))]
    main()
    second = [p.read_bytes() for p in sorted(folder.glob("*.jsonl"))]
    assert len(first) == 3
    assert first == second


def test_row_counts():
    candidates, jobs, outcomes = generate(42)
    assert (len(candidates), len(jobs), len(outcomes)) == (300, 60, 1200)