import pandas as pd 
import numpy as np 
import pywt

from scipy.spatial.distance import cdist
from scipy import signal
from sklearn.linear_model import LinearRegression
from copy import deepcopy
from sklearn.metrics import r2_score, root_mean_squared_error, mean_absolute_error

def rmse(x,y):
    return {'r2': r2_score(x,y), 'rmse': root_mean_squared_error(x,y), 'mae': mean_absolute_error(x,y)}

def recurrence_plot(x, e=3, tau=1, out_size=None):
    # source:https://doi.org/10.1016/j.compag.2026.112431
    
    x = np.asarray(x, dtype=float).ravel()
    # phase-space embedding
    n = len(x)
    m = n - (e - 1) * tau
    Z = np.column_stack([x[k*tau:k*tau+m] for k in range(e)])
    # Euclidean-distance matrix
    D = cdist(Z, Z, metric='euclidean')
    # min-max scaling
    dmin, dmax = D.min(), D.max()
    R = (D - dmin) / (dmax - dmin) #+ 1e-12
    return R

def gasf(x):
    x = np.asarray(x, dtype=float).ravel()

    xmin, xmax = np.min(x), np.max(x)
    x_norm = (2*x - xmax - xmin) / (xmax - xmin + 1e-12)
    x_norm = np.clip(x_norm, -1, 1)

    phi = np.arccos(x_norm)

    G = np.cos(phi[:, None] + phi[None, :])

    return G

"""Code For Preprocessing"""
def split_replicates(t, y):
    train_idx, test_idx = [], []

    for time in np.unique(t):
        idx_time = np.where(t == time)[0]

        # Unique MC values, preserving original order
        mc_unique = pd.unique(y[idx_time])

        if len(mc_unique) >= 3:
            mc_train, mc_test = mc_unique[:2], mc_unique[2]
        elif len(mc_unique) == 2:
            mc_train, mc_test = mc_unique[:1], mc_unique[1]
        else:
            mc_train, mc_test = mc_unique, None

        # Keep all scans belonging to the same physical replicate together
        for mc in mc_train:
            train_idx.extend(idx_time[y[idx_time] == mc])

        if mc_test is not None:
            test_idx.extend(idx_time[y[idx_time] == mc_test])

    return np.array(train_idx), np.array(test_idx)

def znorm(X):
    meanX = np.mean(X,axis=0)
    sdX = np.std(X, axis=0, ddof=1)
    sr,sc = np.shape(X)
    Znorm = np.zeros((sr,sc))
    for i in range(sr):
        Znorm[i,:] = (X[i,:]-meanX)/sdX
    return Znorm

# 一阶导数
def D1(data, wavelength):
    data = np.asarray(data)
    wavelength = np.asarray(wavelength)

    dA = np.diff(data, axis=1)
    dW = np.diff(wavelength)

    return dA / dW

def D2(data):
    """
       :param data: raw spectrum data, shape (n_samples, n_features)
       :return: data after second derivative :(n_samples, n_features)
    """
    data = deepcopy(data)
    if isinstance(data, pd.DataFrame):
        data = data.values
    temp2 = (pd.DataFrame(data)).diff(axis=1)
    temp3 = np.delete(temp2.values, 0, axis=1)
    temp4 = (pd.DataFrame(temp3)).diff(axis=1)
    spec_D2 = np.delete(temp4.values, 0, axis=1)
    return spec_D2

def wave(data):
    """
       :param data: raw spectrum data, shape (n_samples, n_features)
       :return: data after wave :(n_samples, n_features)
    """
    data = deepcopy(data)
    if isinstance(data, pd.DataFrame):
        data = data.values
    def wave_(data):
        w = pywt.Wavelet('db8')  # 选用Daubechies8小波
        maxlev = pywt.dwt_max_level(len(data), w.dec_len)
        coeffs = pywt.wavedec(data, 'db8', level=maxlev)
        threshold = 0.04
        for i in range(1, len(coeffs)):
            coeffs[i] = pywt.threshold(coeffs[i], threshold * max(coeffs[i]))
        datarec = pywt.waverec(coeffs, 'db8')
        return datarec

    tmp = None
    for i in range(data.shape[0]):
        if (i == 0):
            tmp = wave_(data[i])
        else:
            tmp = np.vstack((tmp, wave_(data[i])))

    return tmp

def DT(data):
    """
       :param data: raw spectrum data, shape (n_samples, n_features)
       :return: data after DT :(n_samples, n_features)
    """
    lenth = data.shape[1]
    x = np.asarray(range(lenth), dtype=np.float32)
    out = np.array(data)
    l = LinearRegression()
    for i in range(out.shape[0]):
        l.fit(x.reshape(-1, 1), out[i].reshape(-1, 1))
        k = l.coef_
        b = l.intercept_
        for j in range(out.shape[1]):
            out[i][j] = out[i][j] - (j * k + b)

    return out

def MSC(data):
    """
       :param data: raw spectrum data, shape (n_samples, n_features)
       :return: data after MSC :(n_samples, n_features)
    """
    n, p = data.shape
    msc = np.ones((n, p))

    for j in range(n):
        mean = np.mean(data, axis=0)

    # 线性拟合
    for i in range(n):
        y = data[i, :]
        l = LinearRegression()
        l.fit(mean.reshape(-1, 1), y.reshape(-1, 1))
        k = l.coef_
        b = l.intercept_
        msc[i, :] = (y - b) / k
    return msc

def SNV(data):
    """
        :param data: raw spectrum data, shape (n_samples, n_features)
       :return: data after SNV :(n_samples, n_features)
    """
    m = data.shape[0]
    n = data.shape[1]
    print(m, n)  #
    # 求标准差
    data_std = np.std(data, axis=1)  # 每条光谱的标准差
    # 求平均值
    data_average = np.mean(data, axis=1)  # 每条光谱的平均值
    # SNV计算
    data_snv = [[((data[i][j] - data_average[i]) / data_std[i]) for j in range(n)] for i in range(m)]
    return  np.array(data_snv)

"""Function for Calling the Excel"""
def read_moisture_file(pathfile):
    """
    input   : pathfile is the excel file.
    output  : t (time), y (moisture content), X (absorbance)
    """
    info_df = pd.read_excel(pathfile)
    t = info_df.values[:,0] # time
    y = info_df.values[:,1] # moisture
    X = info_df.values[:,2:] # spectral
    return t,y,X

"""Function for Binning"""
def spectral_binning(X, wavelengths, bin_size=5):
    """
    Mean binning of NIR spectra.

    X           : (n_samples, n_wavelengths)
    wavelengths : (n_wavelengths,)
    bin_size    : number of consecutive wavelengths per bin
    """
    if bin_size == 0:
        return X, wavelengths
    
    n_bins = X.shape[1] // bin_size
    
    # Remove remaining wavelengths if not exactly divisible
    X_trim = X[:, :n_bins * bin_size]
    wl_trim = wavelengths[:n_bins * bin_size]

    # Reshape and calculate mean
    X_bin = X_trim.reshape(
        X.shape[0], n_bins, bin_size
    ).mean(axis=2)

    wl_bin = wl_trim.reshape(
        n_bins, bin_size
    ).mean(axis=1)

    return X_bin, wl_bin

"""Statistical Measures"""
def regression_fits(y, ynew_hat):
    rangey = max(y) - min(ynew_hat)
    rangex = max(ynew_hat) - min(ynew_hat)

    z = np.polyfit(np.ravel(y), np.ravel(ynew_hat), 1)
    return z

