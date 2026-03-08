from fastapi import FastAPI
import numpy as np

app = FastAPI()

@app.post("/predict", summary="Predict purchase probability")
async def predict(data: dict):
    """
    Receives customer data and returns purchase probability.

    Args:
        data (dict): A dictionary containing customer information required 
                     for the prediction model (e.g., 'age', 'income').

    Returns:
        dict: A dictionary containing the 'prediction' key with an integer 
              value (0 or 1) representing the probability of purchase.

    Edge Cases / Exceptions:
        - If the expected keys are missing in the input `data`, the model 
          might fail or return unexpected results in a real scenario.
        - Currently returns a simulated random value for testing purposes.
    """
    prediction = np.random.choice([0, 1])
    return {"prediction": int(prediction)}

