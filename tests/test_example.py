from src.calculations.example import get_sample_df

def test_get_sample_df():
    df = get_sample_df()
    assert df.shape == (3, 2)
    assert list(df.columns) == ["A", "B"]