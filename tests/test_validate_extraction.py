from validate_extraction import compute_metrics

def test_compute_metrics():
    expected = [{"id": 1}, {"id": 2}]
    actual = [{"id": 1}, {"id": 3}]
    metrics = compute_metrics(expected, actual)
    assert metrics["precision"] == 0.5
    assert metrics["recall"] == 0.5
    assert metrics["f1"] == 0.5
