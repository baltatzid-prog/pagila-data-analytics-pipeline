# Pagila – End-to-End Data Analytics Pipeline

*Data Engineering | Data Analytics | Business Intelligence*

---

## 1. Project Overview

### 1.1 Project Background

This educational Capstone Project was developed as part of the Data Analytics in Modern Corporate Business program at the International Hellenic University.
The goal of the project was to design and implement an end-to-end data analytics pipeline using the Pagila PostgreSQL dataset representing a DVD rental business.

### 1.2 Business Case & Objectives

The analysis aims to provide a better understanding of the company's business performance by transforming raw transactional data into insights that support data-driven decision-making.

Considering the company's need to monitor revenue trends and customer activity, the analysis focuses on identifying patterns over time, periods of higher revenue performance, and customers with the greatest contribution to total revenue. 

These insights can support more effectice planning, targeted customer management and the identificution of opportunities to improve overall business performance.

### 1.3 Business Questions

The analysis was designed to address four key business questions:

1. What was the percentage change in total revenue from May to June 2022?
2. Which day of the week recorded the highest average daily revenue?
3. Who were the top five customers in terms of revenue generated in June 2022?
4. Which month recorded the highest number of unique customers generating positive revenue?

### 1.4 Key Findings

- **Monthly Revenue Performance:** Total revenue decreased by 3.52% from May to June 2022, from 11,308.34 to 10,910.47.

- **Weekly Revenue Patterns:** Tuesday recorded the highest average daily revenue, at 19.46, across the reporting period, including days with zero revenue.

- **Customer Revenue Contribution:** The top five customers in June 2022 were Customer IDs 569, 200, 204, 80 and 178, generating a combined revenue of 274.50.

- **Monthly Customer Activity:** May 2022 recorded the highest number of unique customers generating positive revenue, reaching 595 customers.

---

## 2. Technologies Used

### 2.1 Data Source

The project uses the Pagila sample database, a PostgreSQL relational database representing the operations of a fictional DVD rental business.

The dataset consists of 15 source tables used in this project, containing information about customers, films, rentals, payments, inventory, stores, staff and geographical locations.

The database was provided through the educational programme and serves as the primary data source for the development of the data analytics pipeline.

The data is used for educational and analytical purposes.

### 2.2 Technology Stack

- **Databases & Data Warehousing:** PostgreSQL, Google BigQuery
- **Data Integration:** Google Cloud Datastream
- **Programming & Data Transformation:** SQL, Python
- **Tools:** Jupyter Notebook, Beekeeper Studio, WSL / Ubuntu
- **Version Control:** Git, GitHub
- **Visualisation:** Tableau Public, Metabase

### 2.3 Workflow Overview & Data Pipeline Architecture

The project follows an end-to-end data analytics workflow, from data extraction and replication to data transformation, reporting and visualisation.

The architecture is organised into three data layers — Raw, Staging and Reporting — ensuring a clear separation between source data, data preparation and business-oriented analytical datasets.

![Data Pipeline Architecture](images/workflow.png)

---

## 3. Data Visualization

### 3.1 Interactive Tableau Dashboard

An interactive dashboard was developed using Tableau Public to explore revenue performance, customer activity and customer contribution to total revenue.

The dashboard enables users to explore key business metrics through interactive visualisations and date filters.
[Explore the Interactive Tableau Dashboard](https://public.tableau.com/app/profile/dimitra.baltatzidou/viz/PagilaRevenueAnalytics/PagilaRevenueAnalytics)

[![Pagila Revenue Analytics](images/tableau_dashboard.png)](https://public.tableau.com/app/profile/dimitra.baltatzidou/viz/PagilaRevenueAnalytics/PagilaRevenueAnalytics)

### 3.2 Metabase Visualizations

Metabase was used to develop individual visualisations through a direct connection to Google BigQuery.

The visualisations address the same four business questions, demonstrating the use of an alternative Business Intelligence tool for revenue and customer analytics.

#### Daily Revenue

![Daily Revenue](metabase/Daily%20Revenue.png)

#### Average Revenue per Weekday

![Average Revenue per Weekday](metabase/Average%20Revenue%20per%20Weekday.png)

#### Top 5 Customers by Revenue

![Top 5 Customers by Revenue](metabase/Top%205%20Customers%20by%20Revenue.png)

#### Unique Customers per Month

![Unique Customers per Month](metabase/Unique%20Customers%20per%20Month.png)
