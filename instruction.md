# Loan Portfolio Data Analysis Task

## Background
You are given multiple loan datasets representing monthly loan records from different sources. The datasets may contain inconsistencies such as missing values, duplicate records, and varying column names.

## Input Data
All datasets are located in:
/input_artifacts/

Files include:
- loans_jan.csv
- loans_feb.csv
- loans_mar.csv
- loans_apr.csv
- loans_may.csv
- loans_jun.csv

## Task
Perform the following:

1. Standardize all datasets to a consistent schema:
   - customer_id
   - loan_amount
   - repayment_status
   - interest_rate
   - tenure_months

2. Clean the data:
   - Handle missing values appropriately
   - Remove duplicate records

3. For each dataset, compute:
   - average loan amount
   - default rate (percentage of "default")

4. Combine all datasets and compute:
   - overall average loan amount
   - overall default rate

## Output Requirements
Save the final result as a JSON file at:
/logs/agent/output.json

Format:

{
  "monthly_metrics": [
    {
      "month": "jan",
      "average_loan": ...,
      "default_rate": ...
    }
  ],
  "overall_metrics": {
    "average_loan": ...,
    "default_rate": ...
  }
}

## Constraints
- All datasets must be processed
- Output must strictly follow the JSON format
- Missing datasets or incomplete analysis will be penalized