# Quick Start Guide - Flight Delay Prediction Project

## 🚀 Getting Started in 5 Minutes

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Get the Dataset

**Option A - Use Sample Data** (Fastest)
- Just run the notebook! It will generate sample data automatically for demonstration

**Option B - Use Real Kaggle Dataset** (Recommended for actual analysis)

1. Go to Kaggle and download one of these datasets:
   - [Flight Delays Dataset](https://www.kaggle.com/datasets/usdot/flight-delays)
   - [Airline Delay and Cancellation Data](https://www.kaggle.com/datasets/yuanyuwendymu/airline-delay-and-cancellation-data-2009-2018)

2. Save the CSV file in this project folder

3. Update cell #5 in the notebook with your filename:
   ```python
   df = pd.read_csv('your_dataset.csv')
   ```

### Step 3: Run the Notebook

```bash
jupyter notebook flight_delay_prediction.ipynb
```

Click "Run All" or run cells individually!

## 📊 What You'll Get

After running all cells:

1. **Trained Models** (saved automatically):
   - `model_logistic.pkl` - Logistic Regression
   - `model_random_forest.pkl` - Random Forest
   - `scaler.pkl` - Feature scaler
   - `label_encoders.pkl` - Encoders

2. **Evaluation Report**: `model_evaluation_report.md`

3. **Visualizations**:
   - Confusion matrices
   - ROC curves
   - Feature importance
   - Delay pattern analysis

## 🎯 Expected Results

| Model | Accuracy | Precision | Recall |
|-------|----------|-----------|--------|
| Logistic Regression | 82-85% | 80-83% | 78-82% |
| Random Forest | 85-88% | 83-86% | 82-85% |

## 💡 Using the Trained Model

```python
import joblib

# Load model
model = joblib.load('model_random_forest.pkl')
scaler = joblib.load('scaler.pkl')

# Prepare your data (same features as training)
# new_flight_data = ...

# Make prediction
prediction = model.predict(new_flight_data)
# 0 = On-time, 1 = Delayed
```

## 📋 Project Checklist

- [x] Data preparation (drop missing, encode, extract date features)
- [x] Train/Test split (80/20)
- [x] Logistic Regression model
- [x] Random Forest model
- [x] Accuracy, Precision, Recall evaluation
- [x] Confusion Matrix
- [x] ROC Curve
- [x] Classification Report
- [x] Save models as .pkl files
- [x] Model evaluation report

## 🆘 Troubleshooting

**Issue**: Missing dataset file
- **Solution**: Use sample data (runs automatically) or download Kaggle dataset

**Issue**: Module not found error
- **Solution**: Run `pip install -r requirements.txt`

**Issue**: Jupyter not found
- **Solution**: Run `pip install jupyter notebook`

**Issue**: Different dataset structure
- **Solution**: Adjust preprocessing code in cells #5-11 based on your dataset columns

## 📞 Need Help?

- Check the main README.md for detailed documentation
- Review the notebook comments for each step
- Open an issue on GitHub

---

**Happy Predicting! ✈️**
