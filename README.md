# Books Data Visualization and Data Storytelling

## CodeAlpha Data Analytics Internship

### Task 3: Data Visualization

## Project Overview

This project was developed as part of the CodeAlpha Data Analytics Internship. The objective of this project is to transform a books dataset into meaningful visualizations and communicate analytical insights through data storytelling.

The project uses Python visualization libraries to explore book prices, ratings, price segments, and premium-priced books. The generated visualizations help reveal patterns and support data-driven interpretation.

## Dataset

The dataset used in this project contains 1000 book records originally collected through web scraping.

### Dataset Variables

- Title - Name of the book
- Price - Price of the book
- Rating - Numerical rating from 1 to 5
- Availability - Availability status of the book

## Visualization Objectives

1. Understand the overall distribution of book prices.
2. Compare the number of books across rating levels.
3. Analyze average book prices for different ratings.
4. Understand how books are distributed across price ranges.
5. Explore the relationship between book price and rating.
6. Identify the most expensive books in the dataset.
7. Create a visual summary that supports data-driven insights.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Visual Studio Code

## Data Visualization Process

1. Loaded and verified the books dataset.
2. Examined dataset shape and missing values.
3. Visualized the overall book price distribution.
4. Compared the number of books across rating levels.
5. Analyzed average book prices by rating.
6. Created price range segments for book classification.
7. Compared book price distributions across ratings.
8. Identified and visualized the top 10 most expensive books.
9. Created a visual analysis dashboard.
10. Generated a final data story and decision-support insights.

## Visualizations Created

### 1. Book Price Distribution

A histogram with a density curve was created to understand how book prices are distributed across the dataset.

### 2. Number of Books by Rating

A bar chart was used to compare the number of books available at each rating level.

### 3. Average Book Price by Rating

This visualization compares average book prices across different rating categories.

### 4. Books Across Different Price Ranges

Books were classified into four price segments:

- Low (£0-20)
- Medium (£21-40)
- High (£41-60)
- Premium (£60+)

The visualization identifies the dominant pricing segment.

### 5. Book Price Distribution Across Ratings

A box plot was created to compare price variation and median book prices across rating levels.

### 6. Top 10 Most Expensive Books

A horizontal bar chart highlights the ten books with the highest prices in the dataset.

### 7. Books Dataset Visual Analysis Dashboard

A dashboard-style visual summary combines key charts to provide a quick overview of book prices, ratings, average prices, and price segments.

## Data Story and Decision Support

The visual analysis provides insights into book pricing and rating patterns.

Price segmentation helps identify the dominant book pricing category. Rating-based price comparison shows how average prices vary across rating levels.

The analysis also highlights premium-priced books and demonstrates that price distributions can overlap across ratings. This indicates that book rating alone may not fully explain book pricing.

These visual insights can support:

- Pricing analysis
- Product segmentation
- Catalog analysis
- Premium product identification
- Product positioning decisions

## Project Files

- `data_visualization.py` - Complete Python source code.
- `books_dataset.csv` - Dataset used for visualization.
- `01_price_distribution.png` - Book price distribution.
- `02_rating_distribution.png` - Book rating distribution.
- `03_average_price_by_rating.png` - Average price by rating.
- `04_price_range_distribution.png` - Price range segmentation.
- `05_price_rating_relationship.png` - Price and rating comparison.
- `06_top_expensive_books.png` - Top 10 most expensive books.
- `07_books_visual_dashboard.png` - Visual analysis dashboard.

## How to Run the Project

Install the required Python libraries:

```bash
pip install pandas matplotlib seaborn