from stock_forecast_evals.config import TICKERS


def test_mvp_has_ten_unique_tickers():
    assert len(TICKERS) == 10
    assert len(set(TICKERS)) == 10
