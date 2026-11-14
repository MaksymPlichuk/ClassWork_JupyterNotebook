import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

print("Task 1\n")
np.random.seed(42)
days = 30
dates = pd.date_range(start="2026-10-01", periods=days, freq="D")

users = np.random.randint(800, 2000, size=days)
sessions = (users * np.random.uniform(1.2, 1.5, size=days) + np.random.normal(0, 50, size=days)).astype(int)
revenue = np.round(sessions * np.random.uniform(3.5, 5.0, size=days) + np.random.normal(0, 300, size=days), 2)

df = pd.DataFrame({
    "date": dates,
    "users": users,
    "sessions": sessions,
    "revenue": revenue
})

corr_matrix = df[["users", "sessions", "revenue"]].corr()
print("Correlation Matrix:\n", corr_matrix.round(4))

fig, axes = plt.subplots(2, 2, figsize=(13, 9))

#users vs sessions
axes[0, 0].scatter(df["users"], df["sessions"], color="steelblue", alpha=0.8)
axes[0, 0].set_title("Users vs Sessions")
axes[0, 0].set_xlabel("Users")
axes[0, 0].set_ylabel("Sessions")
axes[0, 0].grid(True, linestyle=":", alpha=0.6)

#users vs revenue
axes[0, 1].scatter(df["users"], df["revenue"], color="seagreen", alpha=0.8)
axes[0, 1].set_title("Users vs Revenue")
axes[0, 1].set_xlabel("Users")
axes[0, 1].set_ylabel("Revenue ($)")
axes[0, 1].grid(True, linestyle=":", alpha=0.6)

#sessions vs revenue
axes[1, 0].scatter(df["sessions"], df["revenue"], color="darkorange", alpha=0.8)
axes[1, 0].set_title("Sessions vs Revenue")
axes[1, 0].set_xlabel("Sessions")
axes[1, 0].set_ylabel("Revenue ($)")
axes[1, 0].grid(True, linestyle=":", alpha=0.6)

#динаміка revenue за датами
axes[1, 1].plot(df["date"], df["revenue"], marker="o", color="crimson", linewidth=1.8)
axes[1, 1].set_title("Daily Revenue Over Time")
axes[1, 1].set_xlabel("Date")
axes[1, 1].set_ylabel("Revenue ($)")
axes[1, 1].tick_params(axis="x", rotation=45)
axes[1, 1].grid(True, linestyle=":", alpha=0.6)

plt.tight_layout()
plt.show()

fig.savefig("task1.png", dpi=300, bbox_inches="tight")



print("Task 2\n")
np.random.seed(42)
n_a, n_b = 500, 500
conv_a = np.random.binomial(1, 0.12, size=n_a)  # Базова конверсія ~12%
conv_b = np.random.binomial(1, 0.16, size=n_b)  # Тестова конверсія ~16%

df_ab = pd.DataFrame({
    "group": ["A"] * n_a + ["B"] * n_b,
    "converted": np.concatenate([conv_a, conv_b])
})


summary = df_ab.groupby("group")["converted"].agg(["count", "sum", "mean"])
p_a = summary.loc["A", "mean"]
p_b = summary.loc["B", "mean"]

abs_diff = p_b - p_a
rel_lift = (abs_diff / p_a) * 100

print(f"Group A conversion rate: {p_a:.4f} ({p_a * 100:.2f}%)")
print(f"Group B conversion rate: {p_b:.4f} ({p_b * 100:.2f}%)")
print(f"Absolute difference (B - A): {abs_diff:.4f} ({abs_diff * 100:+.2f} pp)")
print(f"Relative change (Lift): {rel_lift:+.2f}%")

# Розрахунок 95% довірчих інтервалів (метод Вальда через нормальний розподіл)
z_crit = stats.norm.ppf(0.975)

se_a = np.sqrt(p_a * (1 - p_a) / n_a)
se_b = np.sqrt(p_b * (1 - p_b) / n_b)

ci_a = (p_a - z_crit * se_a, p_a + z_crit * se_a)
ci_b = (p_b - z_crit * se_b, p_b + z_crit * se_b)

print(f"\nGroup A 95% CI: [{ci_a[0]:.4f}, {ci_a[1]:.4f}]")
print(f"Group B 95% CI: [{ci_b[0]:.4f}, {ci_b[1]:.4f}]")


groups = ["Group A", "Group B"]
means = [p_a, p_b]
errors = [z_crit * se_a, z_crit * se_b]

plt.figure(figsize=(7, 5))
bars = plt.bar(groups, means, yerr=errors, capsize=8, color=["steelblue", "darkorange"], alpha=0.85, width=0.5)

plt.title("A/B Test Conversion Rates with 95% Confidence Intervals")
plt.ylabel("Conversion Rate")
plt.ylim(0, max(means) + max(errors) + 0.05)
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Додавання числових підписів над стовпчиками
for bar, mean, err in zip(bars, means, errors):
    plt.text(bar.get_x() + bar.get_width() / 2, mean + err + 0.005, f"{mean * 100:.2f}%", ha="center", fontweight="bold")

plt.savefig("task2.png", dpi=300, bbox_inches="tight")
plt.show()



print("Task 3\n")
np.random.seed(42)
population = np.random.exponential(scale=2.0, size=60000) #Генерація несиметричної генеральної сукупності (експоненціальний розподіл, N = 60 000)

print(f"Population mean: {np.mean(population):.4f}, Population std: {np.std(population):.4f}\n")

#Параметри симуляції для перевірки Центральної граничної теореми (ЦГТ)
sample_sizes = [10, 50]
num_samples = 1000

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

for idx, n in enumerate(sample_sizes):
    # Формування 1000 підвибірок розміром n та обчислення їхніх середніх
    sample_means = [np.mean(np.random.choice(population, size=n, replace=False)) for i in range(num_samples)]
    sample_means = np.array(sample_means)

    mean_of_means = np.mean(sample_means)
    std_of_means = np.std(sample_means, ddof=1)

    print(f"Sample size n = {n}:")
    print(f"  Mean of sample means: {mean_of_means:.4f}")
    print(f"  Std of sample means (Standard Error): {std_of_means:.4f}\n")

    #Гістограма вибіркових середніх
    axes[idx].hist(sample_means, bins=30, density=True, color="skyblue", edgecolor="black", alpha=0.75, label="Sample Means")

    #Накладання теоретичної кривої нормального розподілу для наочності ЦГТ
    x_vals = np.linspace(min(sample_means), max(sample_means), 200)
    axes[idx].plot(x_vals, stats.norm.pdf(x_vals, mean_of_means, std_of_means), color="crimson", linewidth=2, label="Normal PDF")

    axes[idx].set_title(f"Distribution of Sample Means (n = {n})")
    axes[idx].set_xlabel("Sample Mean")
    axes[idx].set_ylabel("Density")
    axes[idx].legend()
    axes[idx].grid(True, linestyle=":", alpha=0.6)

plt.tight_layout()
plt.savefig("task3.png", dpi=300, bbox_inches="tight")
plt.show()



print("Task 4\n")
#Формування часового ряду продажів за 90 днів (тренд + сезонність + шум)
np.random.seed(42)
days = 90
dates = pd.date_range(start="2026-08-01", periods=days, freq="D")

trend = np.linspace(100, 180, days)
seasonality = 20 * np.sin(np.arange(days) * (2 * np.pi / 7))
noise = np.random.normal(0, 15, size=days)
sales = np.round(trend + seasonality + noise, 2)

df_sales = pd.DataFrame({
    "date": dates,
    "sales": sales
})

#Додавання 7-денного ковзного середнього та ковзного стандартного відхилення
window_size = 7
df_sales["rolling_mean"] = df_sales["sales"].rolling(window=window_size).mean()
df_sales["rolling_std"] = df_sales["sales"].rolling(window=window_size).std()


print(f"First 10 rows with {window_size}-day rolling metrics:\n")
print(df_sales.head(10))

#Sharex=True для 2 графіків показує 1 вісь Оx
fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

#Вихідні продажі та ковзне середнє
axes[0].plot(df_sales["date"], df_sales["sales"], color="lightgray", marker=".", label="Daily Sales")
axes[0].plot(df_sales["date"], df_sales["rolling_mean"], color="royalblue", linewidth=2.2, label=f"{window_size}-Day Rolling Mean")
axes[0].set_title("Daily Sales and Rolling Mean (90 Days)")
axes[0].set_ylabel("Sales")
axes[0].legend()
axes[0].grid(True, linestyle=":", alpha=0.6)

#Ковзне стандартне відхилення (волатильність)
axes[1].plot(df_sales["date"], df_sales["rolling_std"], color="darkorange", linewidth=2, label=f"{window_size}-Day Rolling Std Dev")
axes[1].set_title(f"Rolling Standard Deviation ({window_size}-Day Window)")
axes[1].set_xlabel("Date")
axes[1].set_ylabel("Standard Deviation")
axes[1].legend()
axes[1].grid(True, linestyle=":", alpha=0.6)

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("task4.png", dpi=300, bbox_inches="tight")
plt.show()