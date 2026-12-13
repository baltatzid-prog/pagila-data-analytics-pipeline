#!/usr/bin/env python
# coding: utf-8

# # Setup - Install Libraries

# In[1]:


# Run the following commands once, in order to install libraries - DO NOT Uncomment this line.

# Uncomment below lines
# get_ipython().run_line_magic('pip', 'install --upgrade pip')
# get_ipython().run_line_magic('pip', 'install google-cloud-bigquery')
# get_ipython().run_line_magic('pip', 'install pandas-gbq -U')
# get_ipython().run_line_magic('pip', 'install db-dtypes')
# get_ipython().run_line_magic('pip', 'install packaging --upgrade')
# !pip3 install --upgrade pip
# !pip install google-cloud-bigquery
# !pip install pandas-gbq -U
# !pip install db-dtypes
# !pip install packaging --upgrade


# # Import libraries

# In[2]:


# Import libraries
from google.cloud import bigquery
import pandas as pd
from pandas_gbq import to_gbq
import os

print('Libraries imported successfully')


# In[3]:


# Set the environment variable for Google Cloud credentials
# Place the path in which the .json file is located.

# Example (if .json is located in the same directory with the notebook)
# os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "at-arch-416714-6f9900ec7.json"

# -- YOUR CODE GOES BELOW THIS LINE
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "/home/balta/credentials/pagila-data-analytics-21e8b9c9d479.json" # Edit path
# -- YOUR CODE GOES ABOVE THIS LINE


# In[4]:


# Set your Google Cloud project ID and BigQuery dataset details

# -- YOUR CODE GOES BELOW THIS

project_id = 'pagila-data-analytics' # Edit with your project id
dataset_id = 'reporting_db' # Modify the necessary schema name: staging_db, reporting_db etc.
table_id = 'rep_revenue_per_customer_and_period' # Modify the necessary table name: stg_customer, stg_city etc.

# -- YOUR CODE GOES ABOVE THIS LINE


# # SQL Query

# In[5]:


# Create a BigQuery client
client = bigquery.Client(project=project_id)

# -- YOUR CODE GOES BELOW THIS LINE

# Define your SQL query here
query = """
WITH payments AS (
    SELECT
        p.payment_id,
        p.customer_id,
        p.rental_id,
        p.payment_amount,
        p.payment_date,
        r.inventory_id,
        i.film_id,
        f.film_title
    FROM `pagila-data-analytics.staging_db.stg_payment` AS p
    INNER JOIN `pagila-data-analytics.staging_db.stg_rental` AS r
        ON p.rental_id = r.rental_id
    INNER JOIN `pagila-data-analytics.staging_db.stg_inventory` AS i
        ON r.inventory_id = i.inventory_id
    INNER JOIN `pagila-data-analytics.staging_db.stg_film` AS f
        ON i.film_id = f.film_id
    WHERE f.film_title <> 'GOODFELLAS SALUTE'
),

customers AS (
    SELECT customer_id
    FROM `pagila-data-analytics.staging_db.stg_customer`
),

reporting_dates AS (
    SELECT *
    FROM `pagila-data-analytics.reporting_db.reporting_periods_table`
    WHERE reporting_period IN ('Day', 'Month', 'Year')
),

revenue_per_period AS (
    SELECT
        'Day' AS reporting_period,
        DATE_TRUNC(DATE(p.payment_date), DAY) AS reporting_date,
        c.customer_id,
        SUM(p.payment_amount) AS total_revenue
    FROM payments AS p
    INNER JOIN customers AS c
        ON p.customer_id = c.customer_id
    GROUP BY 1, 2, 3

    UNION ALL

    SELECT
        'Month' AS reporting_period,
        DATE_TRUNC(DATE(p.payment_date), MONTH) AS reporting_date,
        c.customer_id,
        SUM(p.payment_amount) AS total_revenue
    FROM payments AS p
    INNER JOIN customers AS c
        ON p.customer_id = c.customer_id
    GROUP BY 1, 2, 3

    UNION ALL

    SELECT
        'Year' AS reporting_period,
        DATE_TRUNC(DATE(p.payment_date), YEAR) AS reporting_date,
        c.customer_id,
        SUM(p.payment_amount) AS total_revenue
    FROM payments AS p
    INNER JOIN customers AS c
        ON p.customer_id = c.customer_id
    GROUP BY 1, 2, 3
),

final AS (
    SELECT
        d.reporting_period,
        d.reporting_date,
        r.customer_id,
        r.total_revenue
    FROM reporting_dates AS d
    INNER JOIN revenue_per_period AS r
        ON d.reporting_period = r.reporting_period
        AND d.reporting_date = r.reporting_date
    WHERE d.reporting_period = 'Day'

    UNION ALL

    SELECT
        d.reporting_period,
        d.reporting_date,
        r.customer_id,
        r.total_revenue
    FROM reporting_dates AS d
    INNER JOIN revenue_per_period AS r
        ON d.reporting_period = r.reporting_period
        AND d.reporting_date = r.reporting_date
    WHERE d.reporting_period = 'Month'

    UNION ALL

    SELECT
        d.reporting_period,
        d.reporting_date,
        r.customer_id,
        r.total_revenue
    FROM reporting_dates AS d
    INNER JOIN revenue_per_period AS r
        ON d.reporting_period = r.reporting_period
        AND d.reporting_date = r.reporting_date
    WHERE d.reporting_period = 'Year'
)

SELECT *
FROM final;
"""
# -- YOUR CODE GOES ABOVE THIS LINE

# Execute the query and store the result in a dataframe
df = client.query(query).to_dataframe()

# Explore some records
df.head()


# # Write to BigQuery

# In[9]:


# Define the full table ID
full_table_id = f"{project_id}.{dataset_id}.{table_id}"

# -- YOUR CODE GOES BELOW THIS LINE
# Define table schema based on the project description

schema = [
    bigquery.SchemaField('reporting_period', 'STRING'),
    bigquery.SchemaField('reporting_date', 'DATE'),
    bigquery.SchemaField('customer_id', 'INTEGER'),
    bigquery.SchemaField('total_revenue', 'NUMERIC'),
]
# -- YOUR CODE GOES ABOVE THIS LINE


# In[10]:


print(df.shape)
print(df.dtypes)


# In[11]:


# Create a BigQuery client
client = bigquery.Client(project=project_id)

# Check if the table exists
def table_exists(client, full_table_id):
    try:
        client.get_table(full_table_id)
        return True
    except Exception:
        return False

# Write the dataframe to the table (overwrite if it exists, create if it doesn't)
if table_exists(client, full_table_id):
    # If the table exists, overwrite it
    destination_table = f"{dataset_id}.{table_id}"
    # Write the dataframe to the table (overwrite if it exists)
    to_gbq(df, destination_table, project_id=project_id, if_exists='replace')
    print(f"Table {full_table_id} exists. Overwritten.")
else:
    # If the table does not exist, create it
    job_config = bigquery.LoadJobConfig(schema=schema)
    job = client.load_table_from_dataframe(df, full_table_id, job_config=job_config)
    job.result()  # Wait for the job to complete
    print(f"Table {full_table_id} did not exist. Created and data loaded.")


# In[2]:


# Below line converts your i.pynb file to .py python executable file. Modify the input and output names based
# on the table you are processing.
# Example:
# ! jupyter nbconvert stg_customer.ipynb --to python

# -- YOUR CODE GOES BELOW THIS LINE

# get_ipython().system('python3 -m jupyter nbconvert stg_actor.ipynb --to python')

# -- YOUR CODE GOES ABOVE THIS LINE


# In[32]:


# get_ipython().system('python3 -m pip install nbconvert')


# In[1]:


# get_ipython().system('python3 -m pip install nbconvert -U')


# In[ ]:




