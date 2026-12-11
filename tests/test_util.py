import pytest
import util


def test_get_estimated_price_unloaded_artifacts():
    util.__data_columns = None
    util.__model = None
    with pytest.raises(RuntimeError):
        util.get_estimated_price("Electronic City", 1000, 2, 2)


@pytest.mark.parametrize(
    "sqft,bhk,bath",
    [(-100, 2, 2), (1000, 0, 2), (1000, 2, -1), (0, 2, 2), (1000, -2, 2)],

)
def test_get_estimated_price_invalid_inputs(sqft, bhk, bath):
    with pytest.raises(ValueError):
        util.get_estimated_price("Electronic City", sqft, bhk, bath)
