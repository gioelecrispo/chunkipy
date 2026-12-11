import pytest

from chunkipy.size_estimators import OpenAISizeEstimator
from chunkipy.utils import MissingDependencyError


class TestOpenAISizeEstimator:
    def test_estimate_size(self):
        try:
            estimator = OpenAISizeEstimator()
            text = "This is a test."
            size = estimator.estimate_size(text)
            assert isinstance(size, int)
            assert size > 0
        except MissingDependencyError:
            pytest.skip("tiktoken dependencies are not installed.")
