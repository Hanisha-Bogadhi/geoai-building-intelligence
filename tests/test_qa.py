from shapely.geometry import Polygon
from qa import qa_flags

SQUARE = Polygon([(0, 0), (10, 0), (10, 10), (0, 10)])
BOWTIE = Polygon([(0, 0), (10, 10), (10, 0), (0, 10)])

def test_valid():        assert qa_flags(SQUARE, 100, 0.9) == "ok"
def test_invalid():      assert "invalid" in qa_flags(BOWTIE, 100, 0.9)
def test_tiny():         assert "tiny" in qa_flags(SQUARE, 5, 0.9)
def test_low_conf():     assert "low_confidence" in qa_flags(SQUARE, 100, 0.3)