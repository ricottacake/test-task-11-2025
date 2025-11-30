
import pandas as pd
import sys

def main():
    if len(sys.argv) < 2:
        print("Error: Please provide the CSV filename as an argument.")
        sys.exit(1)
    csv_path = sys.argv[1]
    df = pd.read_csv(csv_path)

    col6 = df['6'].astype(float)
    col7 = df['7'].astype(float)
    
    # Compute prediction: square of col6 plus col7
    predictions = col6 ** 2 + col7

    # Save to predictions.csv
    predictions.to_csv('predictions.csv', index=False, header=False)
    
	# If 'target' column exists, calculate metrics
    if 'target' in df.columns:
        target = df['target'].astype(float)
  		# RMSE
        mse = ((target - predictions) ** 2).mean()
        rmse = mse ** 0.5
        print(f"RMSE: {rmse:.4f}")
    print("Predictions saved to predictions.csv")

if __name__ == '__main__':
    main()
