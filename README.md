# BigQuery FinOps Cashflow Velocity & Anomaly Sentinel (BIGQUERY_DATA)

Leverages TimesFM 2.0 to forecast 90-day cashflow liquidity while identifying hidden margin erosion across Stripe, Asaas, and Bling via automated BQML anomaly detection. Reduces treasury reconciliation overhead by 85% and prevents liquidity gaps through predictive payout-to-settlement latency modeling.

- **Live Cloud Console & OAuth Install:** https://www.cronorio.com.br/platform-hub/apps/bigquery_data/bigquery-finops-cashflow-velocity-anomaly-se
- **REST Execution Endpoint:** `https://www.cronorio.com.br/platform-hub/api/bigquery_data/bigquery-finops-cashflow-velocity-anomaly-se/execute`
- **Webhook Receiver:** `https://www.cronorio.com.br/platform-hub/webhooks/bigquery_data/bigquery-finops-cashflow-velocity-anomaly-se`
- **Commercial License (Stripe / PIX):** https://www.cronorio.com.br/venture-studio/apps/bigquery-finops-cashflow-velocity-anomaly-se/checkout.php?plan=Pro&amount=79

## Run Tests Locally
```bash
pytest test_handler.py -v
```
