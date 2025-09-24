
# Technical Methodology

This document provides a detailed technical expansion of the methodologies used in this project.

### 1. Modern Portfolio Theory (MPT) & Monte Carlo Simulation

The core of the optimization process is MPT, which seeks to maximize portfolio expected return for a given amount of portfolio risk.

* **Portfolio Return:** The expected return of a portfolio is the weighted average of the individual asset returns:
    $E(R_p) = \sum_{i=1}^{n} w_i E(R_i)$

* **Portfolio Risk:** Risk is quantified by the portfolio's standard deviation (volatility), which depends on the individual asset volatilities and their covariances.

* **Simulation:** A Monte Carlo simulation was run 50,000 times. In each iteration, a random set of weights (`w_i`) was generated for the assets. The portfolio's return and volatility were calculated and stored. The collection of these points forms the "cloud" seen in the Efficient Frontier plot. The optimal portfolio is the one with the highest Sharpe Ratio, calculated as:
    $Sharpe Ratio = \frac{E(R_p) - R_f}{\sigma_p}$
    where $R_f$ is the risk-free rate and $\sigma_p$ is the portfolio volatility.

### 2. Risk Analysis: VaR and CVaR

To understand the tail risk of the optimized portfolio, we used two key metrics:

* **Value at Risk (VaR):** This was calculated using the historical simulation method. We took the entire series of the optimal portfolio's daily returns and found the quantile corresponding to a specific confidence level. For example, the **99% VaR was -3.12%**. It answers the question: "What is the minimum loss I can expect on the worst 1% of days?"

* **Conditional Value at Risk (CVaR):** Also known as Expected Shortfall, CVaR measures the expected loss *given* that the loss exceeds the VaR. The **99% CVaR was -4.35%**, providing a more complete picture of the severity of extreme losses.

### 3. Volatility Modeling: GARCH(1,1)

Financial returns exhibit "volatility clustering" (periods of high volatility are followed by more high volatility). A GARCH (Generalized Autoregressive Conditional Heteroskedasticity) model was used to capture this.

* **Model:** A GARCH(1,1) model was chosen, where the `p=1` term (ARCH) relates today's volatility to yesterday's market shock, and the `q=1` term (GARCH) relates it to yesterday's volatility.

* **Parameters:**

    * `alpha (α)`: The ARCH term was **0.0549**.

    * `beta (β)`: The GARCH term was **0.9370**.

* **Findings:** The sum `α + β` was **0.9919**, indicating that shocks to volatility are extremely persistent. The model also used a skewed Student's t-distribution (`skewt`) with **4.89 degrees of freedom** (`eta`) to accurately capture the "fat tails" and asymmetry observed in the portfolio's returns.

### 4. Forecasting: Prophet

Prophet is a time series model that decomposes data into trend, seasonality, and holidays.

* **Components:** For this financial series, only the `yearly_seasonality` and overall `trend` components were enabled. Daily and weekly seasonalities were disabled as they are not typically present in daily asset returns.

* **Application:** The model was fit on the historical daily returns of the optimized portfolio. It then projected the trend and seasonal components forward to generate a one-year forecast.

* **Limitations:** Prophet's primary strength is in modeling business time series with strong seasonal patterns. It is not designed to capture the stochastic and highly volatile nature of financial markets, which is why its forecast appears much smoother than the actual historical data. It serves as a baseline trend forecast rather than a precise market timing tool.