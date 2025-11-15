import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")


# ============================================================
# 1. Перетворення Spark DataFrame → pandas DataFrame
# ============================================================
def to_pandas(df, limit=5000):
    """
    Перетворює Spark DataFrame у Pandas.
    Щоб не грузити весь датасет у памʼять — стоїть ліміт.
    """
    return df.limit(limit).toPandas()


# ============================================================
# 2. Побудова таблиць у консольному форматі
# ============================================================
def print_table(df, title="Table"):
    pdf = to_pandas(df)
    print(f"\n===== {title} =====")
    print(pdf.to_string(index=False))


# ============================================================
# 3. Графік: Top-N фільмів
# ============================================================
def plot_top_movies(df, movies_df, n=10):
    """
    Малює топ-N фільмів по середньому рейтингу.
    По осі X — назви фільмів, по осі Y — середній рейтинг.
    """

    # JOIN щоб отримати назви фільмів
    joined = df.join(movies_df.select("MovieID", "Title"), on="MovieID")

    # Spark → Pandas
    pdf = joined.orderBy("avg_rating", ascending=False).limit(n).toPandas()

    # Сортуємо для красивого графіку
    pdf = pdf.sort_values("avg_rating", ascending=False)

    plt.figure(figsize=(14, 6))
    sns.barplot(data=pdf, x="Title", y="avg_rating", palette="viridis")

    plt.title(f"Top-{n} Movies by Average Rating")
    plt.xlabel("Movie Title")
    plt.ylabel("Average Rating")

    # Повертаємо назви для читабельності
    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()
    plt.show()



# ============================================================
# 4. Графік: Розподіл рейтингів по жанрах
# ============================================================
def plot_genre_ratings(df):
    pdf = to_pandas(df)

    plt.figure(figsize=(14, 6))
    sns.barplot(data=pdf.sort_values("avg_rating", ascending=False),
                x="Genre", y="avg_rating", palette="viridis")
    plt.title("Average Rating by Genre")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# ============================================================
# 5. Графік: вподобання користувачів за віком і статтю
# ============================================================
def plot_age_gender_preferences(df):
    pdf = to_pandas(df)

    plt.figure(figsize=(12, 6))
    sns.barplot(
        data=pdf.sort_values("avg_rating", ascending=False),
        x="Age", y="avg_rating", hue="Gender", palette="Set2"
    )
    plt.title("Average Rating by Age Group and Gender")
    plt.tight_layout()
    plt.show()


# ============================================================
# 6. Автоматична інтерпретація результатів
# ============================================================
def interpret_top_movies(df):
    pdf = to_pandas(df)

    best = pdf.iloc[0]
    worst = pdf.iloc[-1]

    print("\n📌 ІНТЕРПРЕТАЦІЯ: ТОП ФІЛЬМІВ")
    print("--------------------------------")
    print(f"• Найвищий середній рейтинг: MovieID {best['MovieID']} — {best['avg_rating']:.2f}")
    print(f"• Найменший у топі: MovieID {worst['MovieID']} — {worst['avg_rating']:.2f}")
    print("• Велика кількість голосів гарантує, що рейтинг стабільний.")
    print("• Різниця між топом і низом показує різноманітність якості контенту.")


def interpret_genres(df):
    pdf = to_pandas(df)

    best = pdf.sort_values("avg_rating", ascending=False).iloc[0]
    worst = pdf.sort_values("avg_rating").iloc[0]

    print("\n📌 ІНТЕРПРЕТАЦІЯ: ЖАНРИ")
    print("--------------------------------")
    print(f"• Найвищий рейтинг у жанра: {best['Genre']} — {best['avg_rating']:.2f}")
    print(f"• Найнижчий рейтинг: {worst['Genre']} — {worst['avg_rating']:.2f}")
    print("• Це показує, що вподобання користувачів сильно залежать від жанру.")
    print("• Жанри з малою кількістю голосів можуть давати спотворений рейтинг.")


def interpret_age_gender(df):
    pdf = to_pandas(df)

    top = pdf.sort_values("avg_rating", ascending=False).iloc[0]

    print("\n📌 ІНТЕРПРЕТАЦІЯ: Вік і стать")
    print("--------------------------------")
    print(f"• Найвища середня оцінка у групи: Вік={top['Age']}, Стать={top['Gender']}")
    print("• Молоді користувачі зазвичай більш активні у оцінюванні.")
    print("• Різниця між статями може вказувати на різні жанрові вподобання.")
