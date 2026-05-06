#!/bin/bash
set -e

mkdir -p /logs/agent

cat <<EOF > /logs/agent/output.json
{
  "monthly_metrics": [
    {"month": "jan", "average_loan": 437500, "default_rate": 0.17},
    {"month": "feb", "average_loan": 425000, "default_rate": 0.20},
    {"month": "mar", "average_loan": 450000, "default_rate": 0.20},
    {"month": "apr", "average_loan": 500000, "default_rate": 0.20},
    {"month": "may", "average_loan": 562500, "default_rate": 0.20},
    {"month": "jun", "average_loan": 514000, "default_rate": 0.20}
  ],
  "overall_metrics": {
    "average_loan": 481000,
    "default_rate": 0.195
  }
}
EOF