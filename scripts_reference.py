# =============================================================================
# Matriculaciones vehículos electrificados España
# UC3M, Estadística y Empresa, 2025-2026
# github.com/Albertoestudiante/Repositorio-de-GitHub-del-Trabajo-Fin-de-Grado
# =============================================================================

# -----------------------------------------------------------------------------
# utils_tablas.py
# -----------------------------------------------------------------------------
# tabla_estimacion(mod, titulo, nombre_archivo, salida_dir, var_dep, muestra, n_lags_lb=24)
#   mod.params, mod.bse, mod.tvalues, mod.pvalues
#   acorr_ljungbox(resid, lags=[12, 24], model_df=k)
#   jarque_bera(resid)
#   matplotlib.patches.FancyBboxPatch
#
# tabla_correlograma(serie, titulo, nombre_archivo, salida_dir, n_lags=24, model_df=0)
#   acf(serie, nlags=n_lags, fft=True, alpha=0.05)
#   pacf(serie, nlags=n_lags, method='ywm', alpha=0.05)
#   acorr_ljungbox(serie, lags=range(1, n_lags+1), model_df=model_df)
#   GridSpec(1, 3, width_ratios=[2, 2, 3])

# -----------------------------------------------------------------------------
# 01_eda.py
# -----------------------------------------------------------------------------
# pd.read_parquet('datos/electrificados_trabajo.parquet')
# pd.read_csv('datos/totales_mensuales.csv')
# pd.read_csv('datos/precios_combustible_mensual.csv')
# pd.to_datetime(df['FEC_MATRICULA'], format='%d%m%Y')
# df.groupby([periodo, 'CATEGORIA_VEHICULO_ELECTRICO']).size().unstack(fill_value=0)
# plot_acf(serie, lags=36, ax=ax)
# FuncFormatter
# -> outputs/eda/

# -----------------------------------------------------------------------------
# 02_eda_variables.py
# -----------------------------------------------------------------------------
# pd.read_parquet('datos/electrificados_trabajo.parquet')
# groupby(periodo).apply(lambda x: (x['col'] == val).mean() * 100)
# series.div(totales).mul(100)
# df.unstack(fill_value=0)
# FuncFormatter(lambda x, _: f'{x:.1f}%')
# -> outputs/eda_variables/

# -----------------------------------------------------------------------------
# 03_estacionariedad.py
# -----------------------------------------------------------------------------
# scipy.stats.boxcox(serie)                  # lambda_MLE=0.287 -> log
# serie.rolling(12).mean()
# serie.rolling(12).std()
# adfuller(serie, autolag='AIC', regression='ct')
# kpss(serie, regression='ct', nlags='auto')
# serie.diff(12)                             # D=1
# serie.diff(1)                              # d=1
# plot_acf(serie, lags=36)
# plot_pacf(serie, lags=36)
# -> outputs/estacionariedad/

# -----------------------------------------------------------------------------
# 04_correlogramas.py
# -----------------------------------------------------------------------------
# series = [niveles, log, diff12, diff1, diff1_diff12]
# acf(serie, nlags=36, fft=True, alpha=0.05)
# pacf(serie, nlags=36, method='ywm', alpha=0.05)
# acorr_ljungbox(serie, lags=range(1, 37), model_df=0)
# GridSpec(1, 3, width_ratios=[2, 2, 3])
# -> outputs/correlogramas/

# -----------------------------------------------------------------------------
# 05_descomposicion.py
# -----------------------------------------------------------------------------
# STL(serie, period=12, seasonal=13, robust=True).fit()
#   .trend, .seasonal, .resid
# F_T = max(0, 1 - np.var(resid) / np.var(trend + resid))   # 0.941
# F_S = max(0, 1 - np.var(resid) / np.var(seasonal + resid)) # 0.121
# -> outputs/descomposicion/

# -----------------------------------------------------------------------------
# 06_estacionariedad_precio.py
# -----------------------------------------------------------------------------
# pd.read_csv('datos/precios_combustible_mensual.csv')
# STL(log_precio, period=12, seasonal=13, robust=True).fit()
# adfuller(s, autolag='AIC'); kpss(s, nlags='auto')  # s in [p, log_p, d_p, d_log_p]
# scipy.stats.pearsonr(rolling_mean, rolling_std)
# acf(diff_log_p, nlags=32); pacf(diff_log_p, nlags=32)
# -> outputs/estacionariedad_precio/

# -----------------------------------------------------------------------------
# 07_modelo_precio.py
# -----------------------------------------------------------------------------
# ARIMA(log_precio, order=(0,1,1)).fit(method='innovations_mle')
# candidatos: (0,1,1), (1,1,0), (2,1,0), (1,1,1)
# acorr_ljungbox(resid, lags=[12, 24], model_df=k)
# jarque_bera(resid); scipy.stats.shapiro(resid)
# scipy.stats.probplot(resid, plot=ax)
# dummies: AO dic-2014, TC/LS 2022
# tabla_estimacion(res, ...); tabla_correlograma(resid, ...)
# -> outputs/modelo_precio/

# -----------------------------------------------------------------------------
# 07_1_tramo_precio.py
# -----------------------------------------------------------------------------
# subprocess.run(['/home/alberto/bin/x13as', spec_path])
#   spec: arima{model=(0 1 1)}, outlier{critical=3.3, types=(AO LS TC)}
# re.match(r'\s+(AO|LS|TC)(\d{4})\.(\d{2})', line)
# TC_dummy[t] = delta ** (t - tau) for t >= tau   # delta=0.7
# SARIMAX(log_precio, exog=dummies, order=(0,1,1),
#         simple_differencing=True).fit(method='lbfgs')
# log_precio_lin = log_precio - sum(omega_j * dummy_j for j in outliers)
# pd.DataFrame({'log_precio_lin': ...}).to_csv('datos/log_precio_linearizado.csv')
# tabla_estimacion(res, ...); tabla_correlograma(resid, ...)
# scipy.stats.probplot(resid, plot=ax)
# -> outputs/tramo_precio/, datos/log_precio_linearizado.csv

# -----------------------------------------------------------------------------
# 08_identificacion.py
# -----------------------------------------------------------------------------
# modelos m01-m07:
# SARIMAX(endog, order=(...), seasonal_order=(..., 12),
#         simple_differencing=True).fit(method='lbfgs')
# pmdarima.auto_arima(serie, d=1, D=1, m=12, stepwise=True,
#     start_p=0, max_p=3, start_q=0, max_q=3,
#     start_P=0, max_P=2, start_Q=0, max_Q=2,
#     information_criterion='aic', error_action='ignore')
# tabla_estimacion(res, ...); tabla_correlograma(resid, ...)
# -> outputs/identificacion/

# -----------------------------------------------------------------------------
# 09_diagnosis.py
# -----------------------------------------------------------------------------
# m02=ARIMA(1,1,1)(0,1,1)12  m07=ARIMA(1,1,1)(2,1,0)12  m08=ARIMA(0,1,2)(2,1,0)12
# subprocess.run(['/home/alberto/bin/x13as', ...])   # TRAMO por modelo
# SARIMAX(endog, exog=dummies, order=(...), seasonal_order=(..., 12),
#         simple_differencing=True).fit(method='lbfgs')
# z_hat[t] = w_hat[t] + z_hat[t-1] + z[t-12] - z[t-13]   # reconstrucción
# modelos restringidos: m02r=(0,1,1)(0,1,1)12  m07r=(0,1,1)(2,1,0)12
# acorr_ljungbox(resid, lags=[12, 36], model_df=k)
# jarque_bera(resid); scipy.stats.probplot(resid, plot=ax)
# tabla_estimacion(res, ...); tabla_correlograma(resid, ...)
# -> outputs/diagnosis/

# -----------------------------------------------------------------------------
# 10_sarimax.py
# -----------------------------------------------------------------------------
# pd.read_csv('datos/log_precio_linearizado.csv')
# fase 1 — sin dummies:
# SARIMAX(endog, exog=log_precio_lin.values.reshape(-1,1),
#         order=(...), seasonal_order=(..., 12),
#         simple_differencing=True).fit(method='lbfgs')
# fase 2 — TRAMO condicionado al precio:
#   x13 spec: regression{user=(log_precio_lin)}, outlier{critical=3.3}
# exog = pd.concat([log_precio_lin, dummies_tramo], axis=1)
# SARIMAX(endog, exog=exog, ..., simple_differencing=True).fit()
#   -> beta1=-0.049, t=-0.16, p=0.872
# tabla_estimacion(res, ...); tabla_correlograma(resid, ...)
# -> outputs/sarimax/

# -----------------------------------------------------------------------------
# 11_comparativa.py
# -----------------------------------------------------------------------------
# train: dic-2014 -> abr-2025 (n=125)   holdout: may-2025 -> abr-2026 (h=12)
# TRAMO sobre train únicamente
# modelos: m02r, m07r, m07r_sx (exog=precio_real_holdout)
# res = SARIMAX(..., simple_differencing=True).fit()
# fc  = res.get_forecast(steps=12, exog=exog_holdout)
# z_hat[t] = w_hat[t] + z_hat[t-1] + z[t-12] - z[t-13]
# RMSE = np.sqrt(np.mean((log_obs - log_fc)**2))
# MAE  = np.mean(np.abs(log_obs - log_fc))
# var_acum = np.cumsum(psi**2) * sigma2
# ic = scipy.stats.norm.ppf(0.975) * np.sqrt(var_acum)
#   -> m02r: RMSE=0.0810, MAE=0.0536
# -> outputs/comparativa/

# -----------------------------------------------------------------------------
# 12_prediccion.py
# -----------------------------------------------------------------------------
# muestra completa, m02r = ARIMA(0,1,1)(0,1,1)12 + dummies TRAMO
# SARIMAX(endog, exog=dummies, order=(0,1,1), seasonal_order=(0,1,1,12),
#         simple_differencing=True).fit(method='lbfgs')
# psi(B) = (1 + theta1*B)(1 + Theta1*B^12) / ((1-B)(1-B^12))
# var_h  = sigma2 * np.cumsum(psi**2)
# ic_95  = scipy.stats.norm.ppf(0.975) * np.sqrt(var_h)
# z_hat[t] = w_hat[t] + z_hat[t-1] + z[t-12] - z[t-13]
# fc_orig  = np.exp(log_fc)                # mediana distribución predictiva
# -> outputs/prediccion/
