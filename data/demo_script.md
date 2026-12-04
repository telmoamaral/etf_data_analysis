Demo: Transforming Time-Series Data in pandas

Most forecasting models need the data to be stationary. That means the statistical properties should not change over time. Real data almost never satisfies this perfectly, so we need to check for it and fix it when it is not.

In this demo we use three years of daily solar farm output. We start by computing a 30-day rolling mean and standard deviation. The rolling mean traces a clear seasonal wave, high in summer and low in winter. That changing mean is exactly what violates stationarity. The rolling standard deviation rises in summer and falls in winter, so the variance is not stable either.

Rolling statistics give us a visual check. Then we run the Augmented Dickey-Fuller test. It returns a test statistic and a p-value. Below 0.05 means stationary, above means non-stationary. On the raw solar series the p-value is near 0.0969, above 0.05, so we reject stationarity. The visual evidence holds up.

Differencing removes the level and usually the long-term trend. In pandas, diff() replaces each observation with the change from the previous day. One hundred kilowatt-hours today becomes plus twenty relative to yesterday. We rerun ADF on the differenced series and the p-value drops to 0.0098, below 0.05. Stationarity achieved.

The original series shows the seasonal wave. The differenced series oscillates around zero with no visible trend. ARIMA-style models use the differenced series internally.

Train-test splits for time series must preserve chronological order. Unlike standard machine learning, random shuffling is invalid. We hold out the last contiguous block as the test set because forecasting predicts future values from past values.
