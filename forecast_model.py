"""Monthly revenue forecast with a time-based holdout evaluation."""
import pandas as pd, numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

df=pd.read_csv("ecommerce_cleaned_data.csv",parse_dates=["order_date"])
m=df.groupby(df.order_date.dt.to_period("M")).revenue.sum().reset_index(name="revenue")
m["date"]=m.iloc[:,0].dt.to_timestamp(); m["t"]=np.arange(len(m)); m["month"]=m.date.dt.month
m["sin_month"]=np.sin(2*np.pi*m.month/12); m["cos_month"]=np.cos(2*np.pi*m.month/12)
features=["t","sin_month","cos_month"]; train=m.iloc[:-12]; test=m.iloc[-12:]
model=LinearRegression().fit(train[features],train.revenue); pred=model.predict(test[features])
print("Holdout MAE:",mean_absolute_error(test.revenue,pred))
print("Holdout RMSE:",np.sqrt(mean_squared_error(test.revenue,pred)))
future=pd.DataFrame({"t":np.arange(len(m),len(m)+12),"month":np.arange(1,13)})
future["sin_month"]=np.sin(2*np.pi*future.month/12); future["cos_month"]=np.cos(2*np.pi*future.month/12)
future["forecast_revenue"]=model.predict(future[features])
future["month_name"]=pd.date_range("2026-01-01",periods=12,freq="MS").strftime("%Y-%m")
future[["month_name","forecast_revenue"]].to_csv("sales_forecast_2026.csv",index=False)
