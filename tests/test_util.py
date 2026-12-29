import pytest
import util

def test_get_estimated_price_validation():
    with pytest.raises(ValueError):
        util.get_estimated_price("", 1000, 2, 2)
    with pytest.raises(ValueError):
        util.get_estimated_price("   ", 1000, 2, 2)
    with pytest.raises(ValueError):
        util.get_estimated_price(None, 1000, 2, 2)
    with pytest.raises(ValueError):
        util.get_estimated_price(123, 1000, 2, 2)

def test_get_estimated_price_whitespace_strip():
    util.__data_columns = ['1st phase jp nagar', 'electronic city']
    class MockModel:
        def predict(self, x):
            return [50.0]
    util.__model = MockModel()
