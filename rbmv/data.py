"""数据获取（论文 5.1 节）。

- 例 2 行业组合、无风险利率：Kenneth French 数据库（自动下载 zip）
- 例 3 ETF：Yahoo Finance（yfinance，复权价格）
- 例 1 S&P 500：需要 CRSP（WRDS 账号），这里只提供读取本地 CSV 的接口

下载结果缓存在 data/ 目录，避免重复下载。
"""
from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path

import pandas as pd
import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
ETF_TICKERS = ["SPY", "IWM", "IEF", "TLT", "GLD", "GSG"]


def _french_csv(name: str) -> str:
    DATA_DIR.mkdir(exist_ok=True)
    cache = DATA_DIR / f"{name}.csv"
    if not cache.exists():
        resp = requests.get(FRENCH + f"{name}_CSV.zip", timeout=60)
        resp.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(resp.content)) as z:
            cache.write_bytes(z.read(z.namelist()[0]))
    return cache.read_text(errors="ignore")


def _first_table(text: str, date_len: int) -> pd.DataFrame:
    """取 French CSV 里第一个数据块（月度/日度，值加权），百分比转小数。"""
    lines = text.splitlines()
    header, rows = None, []
    for line in lines:
        first = line.split(",")[0].strip()
        if header is None:
            if line.strip().startswith(","):
                header = [c.strip() for c in line.split(",")[1:]]
            continue
        if re.fullmatch(r"\d{%d}" % date_len, first):
            rows.append(line.split(","))
        elif rows:
            break
    df = pd.DataFrame([[float(x) for x in r[1:]] for r in rows], columns=header,
                      index=[r[0].strip() for r in rows])
    fmt = "%Y%m" if date_len == 6 else "%Y%m%d"
    df.index = pd.to_datetime(df.index, format=fmt)
    if date_len == 6:
        df.index = df.index + pd.offsets.MonthEnd(0)
    df = df.where(df > -99.0)  # French 用 -99.99 表示缺失
    return df / 100.0


def french_factors(freq: str = "monthly") -> pd.DataFrame:
    if freq == "monthly":
        return _first_table(_french_csv("F-F_Research_Data_Factors"), 6)
    return _first_table(_french_csv("F-F_Research_Data_Factors_daily"), 8)


def industry_data() -> tuple[pd.DataFrame, pd.Series]:
    """例 2：10 个行业（月度、市值加权）+ 市场组合；返回 (收益, 无风险利率)。"""
    ind = _first_table(_french_csv("10_Industry_Portfolios"), 6)
    ff = french_factors("monthly")
    ind["Market"] = ff["Mkt-RF"] + ff["RF"]
    ind = ind.dropna()
    return ind, ff["RF"].reindex(ind.index)


def etf_data(start: str = "2006-01-01", end: str | None = None) -> tuple[pd.DataFrame, pd.Series]:
    """例 3：6 只 ETF 的日度复权收益 + 日度无风险利率。"""
    DATA_DIR.mkdir(exist_ok=True)
    cache = DATA_DIR / "etf_prices.csv"
    if cache.exists():
        px = pd.read_csv(cache, index_col=0, parse_dates=True)
    else:
        import yfinance as yf
        px = yf.download(ETF_TICKERS, start=start, end=end, auto_adjust=True,
                         progress=False)["Close"][ETF_TICKERS]
        px.to_csv(cache)
    rets = px.pct_change().dropna(how="any")      # 共同样本：GSG 上市（2006-07）之后
    rf = french_factors("daily")["RF"].reindex(rets.index).ffill().fillna(0.0)
    return rets, rf


def sp500_data(path: str) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series]:
    """例 1：读取你从 WRDS/CRSP 整理好的公司层面日度数据。

    CSV 需要的列：
      date      交易日
      permco    公司代码（多股份类别已按前一日市值加权合成到公司层面）
      ret       公司日收益（拆股调整后）
      mktcap    公司总市值（所有股份类别之和）
      in_sp500  当天是否为 S&P 500 成分（0/1）
    返回 (收益宽表, 市值宽表, 成分宽表)，无风险利率另用 french_factors("daily")。
    """
    df = pd.read_csv(path, parse_dates=["date"])
    rets = df.pivot(index="date", columns="permco", values="ret")
    cap = df.pivot(index="date", columns="permco", values="mktcap")
    member = df.pivot(index="date", columns="permco", values="in_sp500").fillna(0).astype(bool)
    return rets, cap, member


def sp500_universe_fn(rets: pd.DataFrame, cap: pd.DataFrame, member: pd.DataFrame,
                      n: int = 50, window: int = 504):
    """月末取当期成分里市值最大的 n 家。

    论文没说明窗口内数据不全的公司怎么处理；这里要求窗口内收益完整，
    不完整就顺延到下一家（复现时请在汇报里注明这一假设）。
    """
    def fn(t: pd.Timestamp) -> list:
        loc = rets.index.get_loc(t)
        hist = rets.iloc[loc - window + 1: loc + 1]
        full = hist.columns[hist.notna().all()]
        c = cap.loc[t][member.loc[t]].dropna()
        c = c[c.index.isin(full)]
        return list(c.sort_values(ascending=False).index[:n])
    return fn
