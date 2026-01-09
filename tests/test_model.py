import pickle
import os
import tempfile
from sklearn.dummy import DummyRegressor

def test_model_loads():
    # Create temporary directory (isolated from production)
    with tempfile.TemporaryDirectory() as tmpdir:
        model_path = os.path.join(tmpdir, "model.pkl")

        # Create and save a dummy model
        model = DummyRegressor(strategy="mean")
        model.fit([[0], [1], [2]], [10, 20, 30])

        with open(model_path, "wb") as f:
            pickle.dump(model, f)

        # Load model back
        with open(model_path, "rb") as f:
            loaded_model = pickle.load(f)

        # Assert model works
        prediction = loaded_model.predict([[1]])
        assert prediction is not None
