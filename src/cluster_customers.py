import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load dataset
data = pd.read_csv('data/Mall_Customers.csv')

# Select features (usually Annual Income and Spending Score)
X = data[['Annual Income (k$)', 'Spending Score (1-100)']]

# Optional: scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Elbow method to find optimal K
inertia = []
K_range = range(1, 11)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X_scaled)
    inertia.append(kmeans.inertia_)

plt.plot(K_range, inertia, marker='o')
plt.xlabel('Number of Clusters (K)')
plt.ylabel('Sum of Squared Distances (Inertia)')
plt.title('Elbow Method For Optimal K')
plt.savefig('outputs/elbow_plot.png')
plt.show()

# Choose optimal k (e.g., 5)
k_optimal = 5
kmeans = KMeans(n_clusters=k_optimal, random_state=42)
clusters = kmeans.fit_predict(X_scaled)
data['Cluster'] = clusters

# Visualize clusters
plt.figure(figsize=(8,6))
for i in range(k_optimal):
    plt.scatter(X_scaled[clusters==i, 0], X_scaled[clusters==i, 1], label=f'Cluster {i}')
plt.xlabel('Annual Income (scaled)')
plt.ylabel('Spending Score (scaled)')
plt.title('Mall Customers Segmentation')
plt.legend()
plt.savefig('outputs/customer_clusters.png')
plt.show()

# Save with cluster labels
data.to_csv('outputs/mall_customers_with_clusters.csv', index=False)
