# Mall Customer Segmentation with K-Means Clustering

This project applies **K-means clustering** to segment mall customers based on their purchase history and attributes using the Mall Customers dataset.

---

## Problem Statement

Retailers need to understand customer groups for targeted marketing and business strategy. Using annual income and spending score, customers are grouped into meaningful clusters.

---

## Dataset

- **Source:** [Kaggle – Mall Customers dataset](https://www.kaggle.com/datasets/shwetabh123/mall-customers)
- **Columns:** CustomerID, Gender, Age, Annual Income (k$), Spending Score (1-100)

---

## Methodology

1. **Data Preparation:**  
   - Read dataset, select key numeric features.
   - Standardize features with `StandardScaler`.
2. **Elbow Method:**  
   - Plot inertia (within-cluster sum of squares) for K=1..10 to find optimal clusters.
3. **K-Means Clustering:**  
   - Fit K-means with chosen K (typically K=5).
   - Assign cluster labels.
4. **Visualization:**  
   - Elbow plot for cluster selection.
   - Scatter plot for customer cluster groups.
5. **Output:**  
   - Cluster-labeled customer CSV (`mall_customers_with_clusters.csv`)
   - Plots (`elbow_plot.jpg`, `customer_clusters.jpg`)

---

## How to Run

1. **Install requirements:**
    ```
    pip install -r requirements.txt
    ```
2. **Save the dataset** as `data/Mall_Customers.csv`.
3. **Run the clustering script:**
    ```
    python src/cluster_customers.py
    ```
4. **Check outputs** in the `outputs/` folder:
    - `mall_customers_with_clusters.csv`
    - `elbow_plot.jpg`
    - `customer_clusters.jpg`

---

## Results

- Used elbow plot to select K=5 as optimal cluster number.
- Cluster assignments reveal high/low income, high/low spending groups.
- Visualizations help interpret business customer segments for marketing and strategy.

---

## Project Structure

mall-customer-clustering/
├─ data/
│ └─ Mall_Customers.csv
├─ outputs/
│ ├─ mall_customers_with_clusters.csv
│ ├─ elbow_plot.jpg
│ └─ customer_clusters.jpg
├─ src/
│ └─ cluster_customers.py
├─ requirements.txt
└─ README.md


---

## Author

CHIRAG O(github.com/Chirag-O2004)

---

## References

- [Kaggle: Mall Customers Dataset](https://www.kaggle.com/datasets/shwetabh123/mall-customers)
- scikit-learn documentation: [K-Means](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html), [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html)
