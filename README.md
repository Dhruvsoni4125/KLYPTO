# NIFTY 50 Intraday Quant Strategy

## Project Overview
This project implements a professional-grade quantitative trading pipeline for NIFTY 50 using a Hidden Markov Model (HMM) for regime detection and an XGBoost-based "Gatekeeper" to filter signals.

## Architecture
- **`src/`**: Modular production logic for Greeks calculation, feature engineering, and ML modeling.
- **`notebooks/`**: Step-by-step research from data acquisition to outlier analysis.
- **`data/`**: Processed datasets including spot, futures, and options Greeks.

## Strategy Highlights
- **Indicators**: EMA 5/15 Crossover.
- **Regime Filter**: 3-state HMM (Bull/Bear/Sideways) trained on IV, Basis, and PCR.
- **Risk Management**: ML-based signal verification and Z-Score outlier detection.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run notebooks in sequence (01 to 07).