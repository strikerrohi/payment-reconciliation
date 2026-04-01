# Payment Reconciliation System

## Problem
Mismatch between platform transactions and bank settlements.

## Solution
This system:
- Matches transactions
- Detects gaps:
  - Late settlements
  - Rounding issues
  - Duplicates
  - Invalid refunds

## How to Run
pip install -r requirements.txt
python main.py

## Assumptions
- Matching based on ID
- Settlement delay: 1-2 days
- Month-end: March 2026

## Limitations
- Cannot handle partial payments
- Assumes unique IDs
- No timezone handling