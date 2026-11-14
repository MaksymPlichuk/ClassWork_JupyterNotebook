import matplotlib.pyplot as plt
import numpy as np

print("Task 1\n")
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"]
planned_sales = [120, 135, 150, 145, 160, 175, 180, 190]
actual_sales = [115, 140, 142, 155, 158, 182, 176, 205]

#Розмір полотна
plt.figure(figsize=(9, 5))
plt.plot(months, planned_sales, marker="o", linestyle="--", color="steelblue", label="Planned Sales")
plt.plot(months, actual_sales, marker="s", linestyle="-", color="darkorange", label="Actual Sales")


plt.title("Planned vs Actual Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales (thousand USD)")
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)

plt.savefig("task1.png", dpi=300, bbox_inches="tight")
plt.show()


print("Task 2\n")

np.random.seed(42)
ages = np.random.randint(18, 76, size=100)
mean_age = np.mean(ages)

plt.figure(figsize=(9, 5))
plt.hist(ages, bins=12, color="skyblue", edgecolor="black", alpha=0.8)

#Вертикальна лінія середнього значення
plt.axvline(mean_age, color="red", linestyle="--", linewidth=2, label=f"Mean Age: {mean_age:.1f}")

plt.title("Age Distribution of 100 People")
plt.xlabel("Age (years)")
plt.ylabel("Frequency (number of people)")
plt.legend()

plt.savefig("task2.png", dpi=300, bbox_inches="tight")
plt.show()


print("Task 3\n")
                        #окіл       відхилення від околу кі-сть чисел
group_a = np.random.normal(loc=78, scale=8, size=30)
group_b = np.random.normal(loc=65, scale=14, size=30)
group_c = np.random.normal(loc=85, scale=5, size=30)

data = [group_a, group_b, group_c]

plt.figure(figsize=(8, 5))
     #будує сам графік розподілу для data   #patch_artist вмикає можливість заливати внутрішню область     #словник налаштувань стилю
plt.boxplot(data, patch_artist=True, boxprops=dict(facecolor="lightgreen", color="darkgreen"))


plt.xticks([1, 2, 3], ["Group A", "Group B", "Group C"])
plt.title("Exam Score Distribution by Student Group")
plt.xlabel("Student Groups")
plt.ylabel("Exam Score")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.savefig("task3.png", dpi=300, bbox_inches="tight")
plt.show()



print("Task 4\n")
dates = [
    "2026-11-08", "2026-11-09", "2026-11-10", "2026-11-11",
    "2026-11-12", "2026-11-13", "2026-11-14"
]
temperature = [12, 14, 11, 9, 10, 13, 15]
humidity = [68, 62, 75, 82, 79, 70, 65]


plt.figure(figsize=(9, 5))
plt.plot(dates, temperature, marker="o", color="crimson", label="Temperature (°C)")
plt.plot(dates, humidity, marker="^", color="royalblue", label="Humidity (%)")


plt.title("Daily Temperature and Humidity (7 Days)")
plt.xlabel("Date")
plt.ylabel("Value")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()

plt.savefig("task4.png", dpi=300, bbox_inches="tight")
plt.show()



print("Task 5\n")
hours = list(range(24))
server_load = [
    22, 18, 15, 14, 16, 20, 32, 48, 65, 78, 84, 88,
    85, 82, 79, 83, 91, 95, 89, 76, 64, 51, 38, 28
]

plt.figure(figsize=(10, 5))
plt.plot(hours, server_load, color="teal", linewidth=2, label="CPU Load (%)")
plt.fill_between(hours, server_load, color="teal", alpha=0.25)


plt.title("Hourly Server Load (24 Hours)")
plt.xlabel("Hour of Day (0-23)")
plt.ylabel("Server Load (%)")
plt.xticks(hours)
plt.ylim(0, 105)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()

plt.savefig("task5.png", dpi=300, bbox_inches="tight")
plt.show()



print("Task 6\n")
months = ["Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
conversion_rate = [2.4, 2.6, 2.5, 2.9, 3.1, 3.4]
retention_rate = [42.0, 44.5, 43.0, 46.0, 48.2, 50.1]
avg_check = [54.0, 56.5, 55.0, 59.0, 62.5, 65.0]
orders_count = [1200, 1350, 1280, 1520, 1690, 1850]


fig, axes = plt.subplots(2, 2, figsize=(11, 7)) #Матриця підграфіків 2x2 розміром 11,7


axes[0, 0].plot(months, conversion_rate, marker="o", color="royalblue")
axes[0, 0].set_title("Conversion Rate (%)")
axes[0, 0].set_ylabel("Percentage (%)")
axes[0, 0].grid(True, linestyle=":", alpha=0.6)


axes[0, 1].plot(months, retention_rate, marker="s", color="seagreen")
axes[0, 1].set_title("Retention Rate (%)")
axes[0, 1].set_ylabel("Percentage (%)")
axes[0, 1].grid(True, linestyle=":", alpha=0.6)


axes[1, 0].plot(months, avg_check, marker="^", color="darkorange")
axes[1, 0].set_title("Average Order Value (USD)")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("USD")
axes[1, 0].grid(True, linestyle=":", alpha=0.6)


axes[1, 1].bar(months, orders_count, color="mediumpurple", alpha=0.85)
axes[1, 1].set_title("Number of Orders")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Orders")
axes[1, 1].grid(axis="y", linestyle=":", alpha=0.6)


fig.suptitle("Product Key Metrics Dashboard", fontsize=14, fontweight="bold") #Загальний заголовок
plt.tight_layout()  #Вирівнює відступи між графіками
plt.show()

fig.savefig("task6.png", dpi=300, bbox_inches="tight")