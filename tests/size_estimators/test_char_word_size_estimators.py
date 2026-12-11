
from chunkipy.size_estimators import CharSizeEstimator, WordSizeEstimator


class TestCharSizeEstimator:
    def test_estimate_size(self):
        estimator = CharSizeEstimator()
        text = "This is a test."
        assert estimator.estimate_size(text) == len(text)


class TestWordSizeEstimator:
    def test_estimate_size(self):
        estimator = WordSizeEstimator()
        text = "This is a test."
        assert estimator.estimate_size(text) == 4  # 4 words
