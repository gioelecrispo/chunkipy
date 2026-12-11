import pytest

from chunkipy.size_estimators.base_size_estimator import BaseSizeEstimator


class TestBaseSizeEstimator:
    def test_abstract_method(self):
        class DummySizeEstimator(BaseSizeEstimator):
            pass

        with pytest.raises(TypeError):
            DummySizeEstimator()
