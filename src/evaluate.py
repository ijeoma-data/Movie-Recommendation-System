from surprise import accuracy


def evaluate_model(model, testset):
    """
    Evaluate the trained recommendation model.
    """

    # Generate predictions
    predictions = model.test(testset)

    # Calculate evaluation metrics
    rmse_value = accuracy.rmse(predictions, verbose=False)
    mae_value = accuracy.mae(predictions, verbose=False)

    print("\nModel Evaluation Results")
    print("-" * 30)
    print(f"RMSE: {rmse_value:.4f}")
    print(f"MAE : {mae_value:.4f}")

    return rmse_value, mae_value