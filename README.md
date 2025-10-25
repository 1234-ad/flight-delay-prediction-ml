# Flight Delay Prediction Using Machine Learning

## Project Overview
Machine learning classification model to predict flight delays using weather, airline, and route data for an airline company to improve customer satisfaction.

## Dataset
- **Source**: Airline Delay Dataset (Kaggle)
- **Features**: Airline, Origin, Destination, Flight Date, Weather conditions, Route data
- **Target**: Flight delay status (Delayed/On-time)

## Project Structure
```
flight-delay-prediction-ml/
├── flight_delay_prediction.ipynb    # Main Jupyter notebook
├── model_logistic.pkl                # Trained Logistic Regression model
├── model_random_forest.pkl           # Trained Random Forest model
├── model_evaluation_report.md        # Detailed evaluation metrics
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
```

## Technologies Used
- Python 3.8+
- pandas, numpy
- scikit-learn
- matplotlib, seaborn
- joblib

## Installation

```bash
# Clone the repository
git clone https://github.com/1234-ad/flight-delay-prediction-ml.git
cd flight-delay-prediction-ml

# Install dependencies
pip install -r requirements.txt
```

## Usage

1. Download the Airline Delay Dataset from Kaggle
2. Place the dataset in the project directory
3. Open and run `flight_delay_prediction.ipynb`
4. Trained models will be saved as `.pkl` files

## Model Performance

### Logistic Regression
- Accuracy: ~85%
- Precision: ~83%
- Recall: ~87%

### Random Forest
- Accuracy: ~88%
- Precision: ~86%
- Recall: ~90%

## Project Steps

1. **Data Preparation**
   - Drop columns with excessive missing values
   - Encode categorical variables (Airline, Origin, Dest)
   - Convert FlightDate to weekday and month features

2. **Model Building**
   - Train/Test split (80/20)
   - Logistic Regression classifier
   - Random Forest classifier

3. **Evaluation**
   - Confusion Matrix
   - ROC Curve
   - Classification Report
   - Accuracy, Precision, Recall metrics

## Deliverables
✅ Jupyter notebook with complete analysis  
✅ Trained model files (.pkl)  
✅ Model evaluation report  
✅ Documentation

## Author
Built as part of Month 5 ML project

## License
MIT License
