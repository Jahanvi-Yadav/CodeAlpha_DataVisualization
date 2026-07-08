import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# CODEALPHA DATA ANALYTICS INTERNSHIP
# TASK 3: DATA VISUALIZATION
# PROJECT: BOOKS DATA VISUALIZATION AND DATA STORYTELLING
# ============================================================


print("=" * 70)
print("BOOKS DATA VISUALIZATION AND DATA STORYTELLING")
print("=" * 70)


# ============================================================
# STEP 1: DEFINE VISUALIZATION OBJECTIVES
# ============================================================

visualization_objectives = [
    "Understand the overall distribution of book prices.",
    "Compare the number of books across rating levels.",
    "Analyze average book prices for different ratings.",
    "Understand how books are distributed across price ranges.",
    "Explore the relationship between book price and rating.",
    "Identify the most expensive books in the dataset.",
    "Create a visual summary that supports data-driven insights."
]

print("\nVISUALIZATION OBJECTIVES:")

for number, objective in enumerate(
    visualization_objectives,
    start=1
):
    print(f"{number}. {objective}")


# ============================================================
# STEP 2: LOAD AND VERIFY DATASET
# ============================================================

df = pd.read_csv("books_dataset.csv")

print("\nDATASET LOADED SUCCESSFULLY")

print("\nDataset Shape:", df.shape)

print("\nDataset Preview:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())


# ============================================================
# STEP 3: PRICE DISTRIBUTION VISUALIZATION
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Price",
    bins=20,
    kde=True
)

plt.title("Distribution of Book Prices")
plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()

plt.savefig(
    "01_price_distribution.png",
    dpi=300
)

plt.show()

print(
    "\nInsight 1: The price distribution shows how books "
    "are spread across different price levels."
)


# ============================================================
# STEP 4: RATING DISTRIBUTION VISUALIZATION
# ============================================================

rating_counts = (
    df["Rating"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(9, 6))

sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values
)

plt.title("Number of Books by Rating")
plt.xlabel("Book Rating")
plt.ylabel("Number of Books")
plt.tight_layout()

plt.savefig(
    "02_rating_distribution.png",
    dpi=300
)

plt.show()

print(
    "Insight 2: The rating distribution helps compare "
    "the availability of books across rating levels."
)


# ============================================================
# STEP 5: AVERAGE PRICE BY RATING
# ============================================================

average_price_by_rating = (
    df.groupby("Rating")["Price"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(9, 6))

sns.barplot(
    data=average_price_by_rating,
    x="Rating",
    y="Price"
)

plt.title("Average Book Price by Rating")
plt.xlabel("Book Rating")
plt.ylabel("Average Price (£)")
plt.tight_layout()

plt.savefig(
    "03_average_price_by_rating.png",
    dpi=300
)

plt.show()

print(
    "Insight 3: Comparing average prices across ratings "
    "shows whether highly rated books are generally "
    "more expensive."
)


# ============================================================
# STEP 6: PRICE RANGE SEGMENTATION
# ============================================================

price_bins = [
    0,
    20,
    40,
    60,
    float("inf")
]

price_labels = [
    "Low (£0-20)",
    "Medium (£21-40)",
    "High (£41-60)",
    "Premium (£60+)"
]

df["Price Range"] = pd.cut(
    df["Price"],
    bins=price_bins,
    labels=price_labels,
    include_lowest=True
)

price_range_counts = (
    df["Price Range"]
    .value_counts()
    .reindex(price_labels)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=price_range_counts.index,
    y=price_range_counts.values
)

plt.title("Books Across Different Price Ranges")
plt.xlabel("Price Range")
plt.ylabel("Number of Books")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    "04_price_range_distribution.png",
    dpi=300
)

plt.show()

print(
    "Insight 4: Price segmentation identifies the "
    "dominant pricing category in the book dataset."
)


# ============================================================
# STEP 7: PRICE VS RATING RELATIONSHIP
# ============================================================

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=df,
    x="Rating",
    y="Price"
)

plt.title("Book Price Distribution Across Ratings")
plt.xlabel("Book Rating")
plt.ylabel("Book Price (£)")
plt.tight_layout()

plt.savefig(
    "05_price_rating_relationship.png",
    dpi=300
)

plt.show()

print(
    "Insight 5: The box plot compares price variation "
    "and median prices across different ratings."
)


# ============================================================
# STEP 8: TOP 10 MOST EXPENSIVE BOOKS
# ============================================================

top_expensive_books = (
    df.nlargest(10, "Price")
    .sort_values("Price")
)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_expensive_books,
    x="Price",
    y="Title"
)

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Book Price (£)")
plt.ylabel("Book Title")
plt.tight_layout()

plt.savefig(
    "06_top_expensive_books.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(
    "Insight 6: The visualization highlights the books "
    "positioned at the highest price levels."
)


# ============================================================
# STEP 9: CREATE VISUAL SUMMARY DASHBOARD
# ============================================================

fig, axes = plt.subplots(
    2,
    2,
    figsize=(15, 11)
)

sns.histplot(
    data=df,
    x="Price",
    bins=20,
    kde=True,
    ax=axes[0, 0]
)

axes[0, 0].set_title(
    "Book Price Distribution"
)


sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values,
    ax=axes[0, 1]
)

axes[0, 1].set_title(
    "Books by Rating"
)

axes[0, 1].set_xlabel(
    "Rating"
)

axes[0, 1].set_ylabel(
    "Number of Books"
)


sns.barplot(
    data=average_price_by_rating,
    x="Rating",
    y="Price",
    ax=axes[1, 0]
)

axes[1, 0].set_title(
    "Average Price by Rating"
)


sns.barplot(
    x=price_range_counts.index,
    y=price_range_counts.values,
    ax=axes[1, 1]
)

axes[1, 1].set_title(
    "Books by Price Range"
)

axes[1, 1].tick_params(
    axis="x",
    rotation=15
)


fig.suptitle(
    "Books Dataset Visual Analysis Dashboard",
    fontsize=18
)

plt.tight_layout()

plt.savefig(
    "07_books_visual_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 10: DATA STORY AND DECISION-SUPPORT INSIGHTS
# ============================================================

average_price = df["Price"].mean()

most_common_rating = (
    df["Rating"]
    .mode()[0]
)

dominant_price_range = (
    df["Price Range"]
    .value_counts()
    .idxmax()
)

highest_average_price_rating = (
    average_price_by_rating
    .loc[
        average_price_by_rating["Price"].idxmax(),
        "Rating"
    ]
)


print("\n" + "=" * 70)

print("FINAL DATA STORY AND KEY INSIGHTS")

print("=" * 70)


print(
    f"\n1. The dataset contains {len(df)} books available "
    "for visual analysis."
)

print(
    f"2. The overall average book price is "
    f"£{average_price:.2f}."
)

print(
    f"3. Rating {most_common_rating} is the most common "
    "rating in the dataset."
)

print(
    f"4. {dominant_price_range} is the dominant price "
    "segment based on the number of books."
)

print(
    f"5. Rating {highest_average_price_rating} has the "
    "highest average book price."
)

print(
    "6. Price distributions overlap across rating levels, "
    "showing that book rating alone may not explain pricing."
)

print(
    "7. The most expensive books can be identified as "
    "premium-priced products for further business analysis."
)

print(
    "8. These visual insights can support pricing analysis, "
    "catalog segmentation, and product positioning decisions."
)


# ============================================================
# FINAL PROJECT SUMMARY
# ============================================================

print("\n" + "=" * 70)

print("TASK 3 PROJECT SUMMARY")

print("=" * 70)

print("Dataset Records       :", len(df))

print("Visualizations Created: 7")

print("Price Segments        :", len(price_labels))

print(
    "Average Book Price    :",
    f"£{average_price:.2f}"
)

print(
    "Dominant Price Range  :",
    dominant_price_range
)

print(
    "\nTask 3: Data Visualization "
    "Completed Successfully."
)

print("=" * 70)