# The last mile logistics auditor

## AmaliTech data engineering project

## Project overview

This project studies delivery performance in the Olist Brazilian
e-commerce dataset. It combines order, customer, review, and product
information to understand where and when delivery delays happen. It also
examines how delivery performance is related to customer review scores.

The main goal is to help a logistics team identify areas that may need
closer attention and improve the delivery experience.
## Executive summary

This project analysed 96,470 delivered orders from the Olist Brazilian E-Commerce dataset to assess last mile delivery performance. Overall, 8.11% of orders arrived late, with Alagoas and Maranhão recording the highest late delivery rates. The analysis also found that late deliveries were associated with lower customer review scores, while March 2018 had the highest late delivery rate among months with at least 100 orders. These findings can help logistics teams identify areas and periods that may require closer attention.

## Project objectives

1.  Measure delivery performance using estimated and actual delivery
    dates.
2.  Identify Brazilian states with higher late delivery rates.
3.  Examine changes in late delivery rates over time.
4.  Study the relationship between delivery performance and customer
    review scores.
5.  Compare late delivery rates across product categories.

## Dataset

The project uses the Olist Brazilian E-Commerce Public Dataset from
Kaggle.

The notebook downloads the dataset with KaggleHub. It uses these files:

1.  `olist_orders_dataset.csv`
2.  `olist_order_reviews_dataset.csv`
3.  `olist_customers_dataset.csv`
4.  `olist_order_items_dataset.csv`
5.  `olist_products_dataset.csv`
6.  `product_category_name_translation.csv`

The dataset is not included in this repository. The notebook downloads
it when it is run.

## Methodology

### Data preparation

The analysis joins orders with customer information and aggregated
review information. Reviews are grouped by order so that each order has
one review summary before the join. The joins use validation checks to
help identify unexpected changes in the number of rows.

Product information is joined to order items. The category translation
file is used to add English category names.

### Delivery performance

The analysis includes orders with a delivered status and a recorded
actual delivery date.

The delivery difference is calculated as:

`Days difference = Estimated delivery date − Actual delivery date`

A positive value means the order arrived before the estimated date. A
negative value means the order arrived after the estimated date.

Delivery results are grouped into three categories:

1.  On Time: delivered on or before the estimated date.
2.  Late: delivered up to five days after the estimated date.
3.  Super Late: delivered more than five days after the estimated date.

### Geographic analysis

The late delivery rate is calculated for each customer state. The rate
is the number of late and super late orders divided by the total number
of eligible delivered orders in that state.

### Monthly analysis

The project calculates the late delivery rate by purchase month. Months
with fewer than 100 delivered orders are excluded from the monthly
chart. Pearson correlation is used to examine the relationship between
monthly order volume and the monthly late delivery rate.

### Customer satisfaction

Average review scores are compared across the three delivery categories.

### Product category analysis

Delivery performance is compared across product categories at order item
level. Categories with fewer than 100 items are excluded from the
category comparison.

## Key findings

The analysis covered 96,470 delivered orders with a recorded customer
delivery date.

1.  Overall, 91.89% of orders were delivered on time.
2.  A total of 8.11% of orders were late. This includes 3.75% classified
    as late and 4.37% classified as super late.
3.  Alagoas had the highest late delivery rate at 23.93%, based on 397
    orders. Maranhão followed at 19.67%, based on 717 orders.
4.  São Paulo had the largest number of orders, with 40,494 orders, and
    a late delivery rate of 5.89%.
5.  March 2018 had the highest late delivery rate among months with at
    least 100 delivered orders, at 21.36%.
6.  Monthly order volume and late delivery rate had a positive Pearson
    correlation of 0.583. The p-value was 0.0055, based on 21 months.
7.  Average review scores were 4.29 for on time orders, 3.46 for late
    orders, and 1.79 for super late orders.
8.  At item level, audio had the highest late delivery rate among
    categories with at least 100 items, at 12.71%. Fashion underwear and
    beach followed at 12.60%, and Christmas supplies at 12.00%.

## Recommendations

1.  Review delivery operations in states with high late delivery rates,
    starting with Alagoas, Maranhão, Piauí, Ceará, and Sergipe.
2.  Check carrier performance, delivery routes, and estimated delivery
    dates in areas with higher late delivery rates.
3.  Review the months with the highest late delivery rates to understand
    whether capacity, carrier availability, or seasonal demand may have
    played a role.
4.  Give special attention to super late deliveries because they are
    linked with lower average review scores in this dataset.
5.  Review fulfilment and shipping processes for product categories with
    higher late delivery rates. Consider the number of items in each
    category when interpreting the results.

## Candidate's choice

The project also examines the relationship between monthly order volume
and late delivery rates. This analysis adds a business perspective
because a logistics team needs to understand whether periods with more
orders also experience more delivery problems. The observed correlation
can help identify periods for further investigation. It does not show
that higher order volume causes late deliveries.

## Limitations

1.  The delivery analysis includes only orders marked as delivered with
    a recorded actual delivery date.
2.  The dataset does not explain why a delivery was late.
3.  The monthly correlation is based on 21 monthly observations and does
    not prove cause and effect.
4.  Product category comparisons use order items, not unique orders. One
    order may contain items from more than one category.
5.  Some states and product categories have small sample sizes. Their
    rates should be interpreted with care.

## Project files

The main project notebook is
`Zo_Lalaina_AmaliTech_Project_Challenge.ipynb`.

The notebook also exports these result tables to the `outputs` folder
when it is run:

1.  `monthly_delivery_performance.csv`
2.  `state_delivery_performance.csv`
3.  `customer_satisfaction_by_delivery.csv`
4.  `category_delivery_performance.csv`
5.  6. [View or download the PowerPoint presentation](Zo_Lalaina_AmaliTech_Logistics_Project_Presentation.pptx)
6.  [View or download the HTML notebook](Zo_Lalaina_AmaliTech_Project_Challenge.html)

## How to run the project

1.  Clone or download this repository.

2.  Install Python and Jupyter Notebook.

3.  Install the required packages:

    `pip install pandas numpy matplotlib scipy kagglehub`

4.  Open the notebook in Jupyter.

5.  Run the cells in order.

6.  KaggleHub will download the dataset when the data loading cell runs.

You may need to accept Kaggle's dataset access terms and configure
Kaggle access before downloading the data.

## Tools used

1.  Python
2.  Pandas
3.  NumPy
4.  Matplotlib
5.  SciPy
6.  Jupyter Notebook
7.  KaggleHub
