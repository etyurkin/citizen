import sys
sys.path.insert(0, "src")
from citizen import parse_plain_words, ParkingTicket, extension_text, screening_text

def test_parse():
    r = parse_plain_words("parking ticket PQ393537 plate DKJJ387 unfair")
    assert r["penalty"] == "PQ393537"
    assert r["plate"] == "DKJJ387"

def test_texts():
    t = ParkingTicket("PQ393537", "DKJJ387", "4 December 2026 18:01", "3 Airley Cres", "$80.39", "I was detained in hospital.")
    assert "PQ393537" in extension_text(t)
    assert "cancelled in full" in screening_text(t)

if __name__ == "__main__":
    test_parse(); test_texts(); print("2 tests passed")
