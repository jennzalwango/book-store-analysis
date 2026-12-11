
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="muted")

# =====================================
# 1. LOAD RAW DATA
# =====================================

df = pd.read_csv("data/raw/all_books.csv")

print("RAW DATASET")
print(df.head())

print("\nDataset dimensions:", df.shape)


# =====================================
# 2. INSPECT DATA TYPES
# =====================================

print("\nDATA TYPES")
print(df.dtypes)


# =====================================
# 3. CHECK MISSING VALUES
# =====================================

print("\nMISSING VALUES")
print(df.isnull().sum())


# =====================================
# 4. CHECK DUPLICATES
# =====================================

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# =====================================
# 5. CLEAN PRICE COLUMN
# =====================================

df["price"] = (
    df["price"]
    .str.replace("£", "", regex=False)
    .astype(float)
)


# =====================================
# 6. CONVERT RATINGS TO NUMBERS
# =====================================

rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["rating"] = df["rating"].map(rating_mapping)


# =====================================
# 7. CLEAN AVAILABILITY
# =====================================

df["availability"] = (
    df["availability"]
    .str.strip()
)


# =====================================
# 8. CHECK DATA QUALITY
# =====================================

print("\nCLEANED DATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

print("\nRATING DISTRIBUTION")
print(df["rating"].value_counts().sort_index())


# =====================================
# 9. SAVE CLEANED DATA
# =====================================

df.to_csv(
    "data/processed/cleaned_books.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

print("\nFINAL DATASET PREVIEW")
print(df.head())

print("\nFinal dataset dimensions:", df.shape)


# =====================================
# 10. DESCRIPTIVE STATISTICS
# =====================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

print("\nPRICE STATISTICS")
print(df["price"].describe())

print("\nRATING STATISTICS")
print(df["rating"].describe())


# =====================================
# 11. MOST COMMON RATINGS
# =====================================

print("\nRATING DISTRIBUTION")

rating_counts = df["rating"].value_counts().sort_index()

print(rating_counts)


# =====================================
# 12. PERCENTAGE OF FIVE-STAR BOOKS
# =====================================

five_star_count = (df["rating"] == 5).sum()

five_star_percentage = (
    five_star_count / len(df)
) * 100

print("\nFive-star books:", five_star_count)

print(
    "Percentage of five-star books:",
    round(five_star_percentage, 2), "%"
)


# =====================================
# 13. MOST EXPENSIVE BOOKS
# =====================================

print("\nTOP 10 MOST EXPENSIVE BOOKS")

top_expensive = df.nlargest(
    10, "price"
)[["book_title", "price", "rating"]]

print(top_expensive)


# =====================================
# 14. PRICE AND RATING CORRELATION
# =====================================

correlation = df["price"].corr(
    df["rating"]
)

print("\nPRICE-RATING CORRELATION:")
print(round(correlation, 3))


# =====================================
# 15. SET VISUALISATION STYLE
# =====================================

sns.set_theme(style="whitegrid")

# =====================================
# 16. PRICE DISTRIBUTION
# =====================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="price",
    bins=20,
    kde=True
)

plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("data/processed/price_distribution.png")
plt.show()


# =====================================
# 17. RATING DISTRIBUTION
# =====================================

plt.figure(figsize=(8, 5))
colors = ["#d73027", "#fc8d59", "#fee08b", "#91cf60", "#1a9850"]
sns.countplot(data=df, x="rating", hue="rating", palette=colors, legend=False)


plt.title("Distribution of Book Ratings")
plt.xlabel("Rating (1-5 stars)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("data/processed/rating_distribution.png")
plt.show()


# =====================================
# 18. PRICE VS RATING
# =====================================

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="rating",
    y="price"
)

plt.title("Relationship Between Book Price and Rating")
plt.xlabel("Rating (1-5 stars)")
plt.ylabel("Price (£)")

plt.tight_layout()
plt.savefig("data/processed/price_vs_rating.png")
plt.show()


# =====================================
# 19. PRICE DISTRIBUTION BY RATING
# =====================================

plt.figure(figsize=(9, 6))

sns.boxplot(
    data=df,
    x="rating",
    y="price"
)

plt.title("Book Price Distribution by Rating")
plt.xlabel("Rating (1-5 stars)")
plt.ylabel("Price (£)")

plt.tight_layout()
plt.savefig("data/processed/price_by_rating.png")
plt.show()


print("\nEDA COMPLETED SUCCESSFULLY!")

print("\n========== KEY FINDINGS ==========")

print("Average book price: £", round(df["price"].mean(), 2))

print("Most common rating:",
      df["rating"].mode()[0], "stars")

print("Price-rating correlation:",
      round(df["price"].corr(df["rating"]), 3))

print("\nRating frequency:")
print(df["rating"].value_counts().sort_index())

print("\nFive most expensive books:")
print(df.nlargest(5, "price")[["book_title", "price", "rating"]])
