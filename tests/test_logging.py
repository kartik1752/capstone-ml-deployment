import tempfile, os

def log_prediction(data, logfile):
    with open(logfile, "w") as f:
        f.write(str(data))

def test_logging_writes():
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        log_prediction({"input": [1,2,3], "pred": 0.5}, tmp.name)
        assert os.path.exists(tmp.name)
        with open(tmp.name) as f:
            assert "pred" in f.read()
