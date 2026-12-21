import pytest
import util


def test_get_estimated_price_validation():
    with pytest.raises(ValueError):
        util.get_estimated_price(None, 1000, 2, 2)
    with pytest.raises(ValueError):
        util.get_estimated_price(123, 1000, 2, 2)
    with pytest.raises(ValueError):
        util.get_estimated_price("", 1000, 2, 2)
    with pytest.raises(ValueError):
        util.get_estimated_price("   ", 1000, 2, 2)


def test_get_estimated_price_whitespace_and_normal(monkeypatch):
    class MockModel:
        def __init__(self):
            self.calls = []

        def predict(self, X):
            self.calls.append(list(X[0]))
            return [50.0]

    mock_model = MockModel()
    monkeypatch.setattr(
        util,
        "__data_columns",
        ["total_sqft", "bath", "bhk", "location1", "location2"],
    )
    monkeypatch.setattr(util, "__model", mock_model)

    # Test whitespace-padded valid location
    price = util.get_estimated_price("  LOCATION1  ", 1000, 2, 2)
    assert price == 50.0
    assert mock_model.calls[-1] == [1000, 2, 2, 1, 0]

    # Test normal location prediction
    price2 = util.get_estimated_price("location2", 1000, 2, 2)
    assert price2 == 50.0
    assert mock_model.calls[-1] == [1000, 2, 2, 0, 1]
