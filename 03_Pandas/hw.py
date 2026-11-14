import pandas as pd

print("Task 1\n")
data = {
    "Title": [
        "Atomic Habits",
        "The Psychology of Money",
        "Sapiens: A Brief History of Humankind",
        "Thinking, Fast and Slow",
        "The 7 Habits of Highly Effective People",
        "Deep Work"
    ],
    "Author": [
        "James Clear",
        "Morgan Housel",
        "Yuval Noah Harari",
        "Daniel Kahneman",
        "Stephen Covey",
        "Cal Newport"
    ],
    "Publication Year": [2008, 2016, 2022, 2004, 2019, 2009],
    "Price": [650, 520, 890, 740, 580, 1100]
}

df_books = pd.DataFrame(data)
print("Full DataFrame:\n", df_books)

avg_price = df_books["Price"].mean()
print(f"\nAverage book price: {avg_price:.2f}")

recent_books = df_books[df_books["Publication Year"] > 2015]
print("\nBooks published after 2015:\n", recent_books)

sorted_books = df_books.sort_values(by="Price", ascending=True)
print("\nDataFrame sorted by price (ascending):\n", sorted_books)


print("\nTask 2\n")

sample_orders = pd.DataFrame({
    "Order ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112],
    "Customer": ["Smith", "Johnson", "Smith", "Brown", "Davis", "Johnson",
                 "Smith", "Wilson", "Brown", "Davis", "Smith", "Wilson"],
    "Date": ["2026-11-01", "2026-11-02", "2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05",
             "2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09", "2026-11-10", "2026-11-11"],
    "Amount": [1200, 450, 3100, 890, 1500, 620, 2400, 300, 1750, 950, 4100, 1100]
})
sample_orders.to_csv("orders.csv", index=False)
df_orders = pd.read_csv("orders.csv")


print("First 10 rows:\n", df_orders.head(10))

orders_per_client = df_orders["Customer"].value_counts()
print("\nNumber of orders per customer:\n", orders_per_client)


max_order = df_orders["Amount"].max()
min_order = df_orders["Amount"].min()
print(f"\nMaximum order amount: {max_order}, Minimum order amount: {min_order}")

total_sum = df_orders["Amount"].sum()
print(f"Total amount of all orders: {total_sum}")


print("\nTask 3\n")

food_data = {
    "Product": [
        "Chicken Breast", "Cottage Cheese", "Oatmeal", "Dark Chocolate", "Chicken Eggs",
        "Buckwheat", "Almonds", "Salmon", "Greek Yogurt", "Butter"
    ],
    "Category": [
        "Meat & Fish", "Dairy", "Grains", "Sweets", "Meat & Fish",
        "Grains", "Nuts", "Meat & Fish", "Dairy", "Dairy"
    ],
    "Calories": [165, 121, 389, 546, 155, 343, 579, 208, 97, 717],
    "Proteins": [31.0, 18.0, 16.9, 4.9, 13.0, 13.3, 21.2, 20.0, 9.0, 0.8]
}

df_food = pd.DataFrame(food_data)
print("Full DataFrame:\n", df_food)

high_cal = df_food[df_food["Calories"] > 300]
print("\nProducts with more than 300 calories:\n", high_cal)


avg_protein_by_cat = df_food.groupby("Category")["Proteins"].mean()
print("\nAverage protein by category:\n", avg_protein_by_cat)


sorted_food = df_food.sort_values(by="Calories", ascending=False)
print("\nDataFrame sorted by calories (descending):\n", sorted_food)


print("\nTask 4\n")
emp_data = {
    "Name": ["Alex", "Maria", "John", "Alex", "Anna", "Maria", "John", "Anna"],
    "Project": ["CRM", "Mobile App", "CRM", "Analytics", "Mobile App", "Analytics", "Mobile App", "CRM"],
    "Hours": [45, 38, 50, 30, 42, 25, 35, 28]
}

df_emp = pd.DataFrame(emp_data)
print("Original DataFrame:\n", df_emp)

hours_by_emp = df_emp.groupby("Name")["Hours"].sum()
print("\nTotal hours per employee:\n", hours_by_emp)

hours_by_proj = df_emp.groupby("Project")["Hours"].sum()
print("\nTotal hours per project:\n", hours_by_proj)

top_emp_name = hours_by_emp.idxmax()
top_emp_hours = hours_by_emp.max()
print(f"\nEmployee with the most hours: {top_emp_name} ({top_emp_hours} hrs)")


print("\nTask 5\n")
tickets_data = {
    "Movie": [
        "Dune: Part Two", "Oppenheimer", "Interstellar", "Dune: Part Two",
        "Oppenheimer", "Interstellar", "Dune: Part Two", "Oppenheimer",
        "Interstellar", "Avatar 2", "Avatar 2", "Avatar 2"
    ],
    "City": [
        "Kyiv", "Kyiv", "Kyiv", "Lviv",
        "Lviv", "Lviv", "Odesa", "Odesa",
        "Odesa", "Kyiv", "Lviv", "Odesa"
    ],
    "Tickets Sold": [540, 420, 390, 480, 350, 310, 410, 290, 270, 600, 450, 380]
}

df_tickets = pd.DataFrame(tickets_data)
print("Full DataFrame:\n", df_tickets)

tickets_by_movie = df_tickets.groupby("Movie")["Tickets Sold"].sum()
print("\nTickets sold per movie:\n", tickets_by_movie)


tickets_by_city = df_tickets.groupby("City")["Tickets Sold"].sum()
print("\nTickets sold per city:\n", tickets_by_city)


top_movie = tickets_by_movie.idxmax()
top_sales = tickets_by_movie.max()
print(f"\nTop-selling movie: '{top_movie}' ({top_sales} tickets)")


print("\nTask 6\n")
df_clients = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Name": ["Andrew", "Helen", "Max", "Irene", "Taras"],
    "City": ["Lviv", "Kyiv", "Kharkiv", "Dnipro", "Odesa"]
})

df_orders = pd.DataFrame({
    "Customer ID": [1, 2, 1, 3, 5, 2],
    "Order": ["Laptop", "Monitor", "Mouse", "Keyboard", "Headphones", "Webcam"],
    "Cost": [32000, 11500, 1400, 3200, 4500, 2800]
})

print("Clients table:\n", df_clients)
print("\nOrders table:\n", df_orders)

merged_df = pd.merge(   #Об'єднання таблиць за id
    df_clients,
    df_orders,
    left_on="ID",
    right_on="Customer ID",
    how="left"
)

result_df = (
    merged_df.groupby(["ID", "Name", "City"], as_index=False)["Cost"]
    .sum()
    .rename(columns={"Cost": "Total Cost"})
)

print("\nSummary DataFrame by customer:\n", result_df)