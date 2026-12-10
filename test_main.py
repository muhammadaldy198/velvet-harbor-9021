import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINAL = "Nak, tasbih Ibu tinggal sembilan puluh sembilan, yang di pergelanganmu itu gelang."
INCUMBENT = "Makan yang banyak, Nak, biar nggak kurus. Kalau kurus, tetangga nanyanya ke Ibu."


def run():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert r.returncode == 0, r.stderr
    return out.read_bytes(), out.read_text(encoding="utf-8")


def test_gate_and_determinism():
    raw1, t1 = run()
    raw2, t2 = run()
    assert raw1 == raw2 == FINAL.encode("utf-8") == t1.encode("utf-8")
    assert 1 <= len(t1) <= 200
    assert t1.strip() and "\n" not in t1 and "\r" not in t1
    assert t1 == FINAL
    assert t1 != INCUMBENT
    assert t1.endswith("gelang.")
    assert len(t1.encode("utf-8")) == 82
    assert t1.count("tasbih") == 1
    assert "sembilan puluh sembilan" in t1
    assert t1.startswith("Nak,")
    assert "." == t1[-1]


if __name__ == "__main__":
    test_gate_and_determinism()
    print("PASS len=", len(FINAL))
