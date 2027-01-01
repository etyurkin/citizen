import sys
sys.path.insert(0, "src")
from qa import answer

def test_parking():
    a = answer("How do I dispute a parking ticket in Toronto?")
    assert "screening" in a.lower()

def test_ei():
    a = answer("What is EI sickness benefits?")
    assert "26 weeks" in a

def test_unknown():
    a = answer("What is the moon made of?")
    assert "do not know" in a.lower()

if __name__ == "__main__":
    test_parking(); test_ei(); test_unknown(); print("3 tests passed")
