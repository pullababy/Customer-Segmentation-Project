
import pandas as pd

# Load customer dataset
data = pd.read_csv("dataset/Mall_Customers.csv")

# 1. Display first five records
print("\nFirst 5 Customers:")
print(data.head())

# 2. Display total rows and columns
print("\nDataset Shape:")
print(data.shape)

# 3. Display column names
print("\nColumn Names:")
print(data.columns)

# 4. Display dataset information
print("\nDataset Information:")
data.info()

# 5. Display statistical summary
print("\nStatistical Summary:")
print(data.describe())

# 6. Check missing values
print("\nMissing Values:")
print(data.isnull().sum())


# CUSTOMER DATA ANALYSIS

# 1. Average customer age
print("\nAverage Customer Age:")
print(data["Age"].mean())

# 2. Average annual income
print("\nAverage Annual Income:")
print(data["Annual Income (k$)"].mean())

# 3. Average spending score
print("\nAverage Spending Score:")
print(data["Spending Score (1-100)"].mean())

# 4. Gender-wise customer count
print("\nGender-wise Customer Count:")
print(data["Gender"].value_counts())

# 5. Gender-wise average spending
print("\nGender-wise Average Spending:")
print(data.groupby("Gender")["Spending Score (1-100)"].mean())

# 6. Top 10 high-spending customers
print("\nTop 10 High-Spending Customers:")
print(data.nlargest(10, "Spending Score (1-100)"))


import matplotlib.pyplot as plt
import seaborn as sns

# Set visualization style
sns.set_style("whitegrid")

# 1. Age Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data["Age"], bins=10, kde=True)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.savefig("visualizations/age_distribution.png")
plt.show()

# 2. Annual Income Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data["Annual Income (k$)"], bins=10, kde=True)
plt.title("Annual Income Distribution")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Number of Customers")
plt.savefig("visualizations/income_distribution.png")
plt.show()

# 3. Spending Score Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data["Spending Score (1-100)"], bins=10, kde=True)
plt.title("Spending Score Distribution")
plt.xlabel("Spending Score")
plt.ylabel("Number of Customers")
plt.savefig("visualizations/spending_distribution.png")
plt.show()

# 4. Income vs Spending
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=data,
    x="Annual Income (k$)",
    y="Spending Score (1-100)"
)
plt.title("Annual Income vs Spending Score")
plt.savefig("visualizations/income_vs_spending.png")
plt.show()

print("\nAll visualizations created successfully!")


from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Select features for customer segmentation
X = data[["Annual Income (k$)", "Spending Score (1-100)"]]

# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Elbow Method
wcss = []

for k in range(1, 11):
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_scaled)

    wcss.append(kmeans.inertia_)

# Plot Elbow Graph
plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), wcss, marker="o")

plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("WCSS")
plt.xticks(range(1, 11))
plt.savefig("visualizations/elbow_method.png")
plt.show()

print("Elbow Method completed successfully!")


from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Select customer features
X = data[["Annual Income (k$)", "Spending Score (1-100)"]]

# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Calculate WCSS
wcss = []

for k in range(1, 11):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)
    wcss.append(model.inertia_)

# Display Elbow Graph
plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), wcss, marker="o")

plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.xticks(range(1, 11))
plt.savefig("visualizations/elbow_method.png")
plt.show()


# Train K-Means model

kmeans = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)

# Assign cluster labels
data["Cluster"] = kmeans.fit_predict(X_scaled)

# Display customer groups
print("\nCustomer Segmentation Results:")
print(data[["CustomerID", "Annual Income (k$)",
            "Spending Score (1-100)", "Cluster"]].head(10))

# Count customers in each cluster
print("\nCustomers in Each Cluster:")
print(data["Cluster"].value_counts().sort_index())


# Visualize Customer Segments

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=data,
    x="Annual Income (k$)",
    y="Spending Score (1-100)",
    hue="Cluster",
    palette="Set1",
    s=100
)

plt.title("Customer Segmentation using K-Means")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.legend(title="Customer Cluster")

plt.savefig("visualizations/customer_segments.png")
plt.show()

print("\nCustomer segmentation visualization completed!")


# Analyze Customer Segments

cluster_analysis = data.groupby("Cluster").agg({
    "CustomerID": "count",
    "Age": "mean",
    "Annual Income (k$)": "mean",
    "Spending Score (1-100)": "mean"
})

cluster_analysis.rename(
    columns={"CustomerID": "Number of Customers"},
    inplace=True
)

print("\nCustomer Segment Analysis:")
print(cluster_analysis.round(2))


# Export customer segmentation results

data.to_csv(
    "report/customer_segmentation_results.csv",
    index=False
)

cluster_analysis.to_csv(
    "report/cluster_analysis_summary.csv"
)

print("\nCustomer segmentation files exported successfully!")
