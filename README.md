# E-Commerce Business Analytics Project

## Dataset notice
This is a **simulated educational dataset**, generated with a fixed random seed. It is not a real company's transaction history. The project intentionally includes missing values, duplicate rows, and quantity outliers in the raw file so the cleaning workflow can be demonstrated.

## Files
- `ecommerce_raw_data.csv`: raw dataset (includes controlled quality issues)
- `ecommerce_cleaned_data.csv`: cleaned dataset with engineered date and margin features
- `analysis.py`: reproducible cleaning and KPI analysis
- `dashboard.py`: interactive Streamlit dashboard
- `forecast_model.py`: monthly revenue forecast with holdout evaluation
- `sales_forecast_2026.csv`: 12-month forecast output
- `forecast_model_metrics.json`: holdout evaluation metrics
- `visualizations/`: 15 EDA charts
- `Project_Report.pdf`: written report with findings and recommendations

## Run
```bash
pip install -r requirements.txt
python analysis.py
streamlit run dashboard.py
```
Dashboard runs locally in your browser. All monetary values are illustrative USD.
