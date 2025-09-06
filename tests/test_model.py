def test_model_dummy():
    # Dummy test for model loading/prediction
    x = [0, 1, 2]
    y = [i * 2 for i in x]
    assert y == [0, 2, 4]
