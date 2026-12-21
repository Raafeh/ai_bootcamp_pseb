import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105],
    "customer": ["Ali", "Sara", "Ahmed", "Ali", "Sara"],
    "status": ["DELIVERED", "CANCELLED", "DELIVERED", "DELIVERED", "RETURNED"]
})

items = pd.DataFrame({
    "order_id": [101, 101, 102, 103, 103, 104, 105],
    "product": ["Mouse", "Keyboard", "Monitor", "Mouse", "Headphones", "Keyboard", "Monitor"],
    "quantity": [2, 1, 1, 3, 2, 1, 2],
    "unit_price": [500, 1500, 5000, 500, 1000, 1500, 5000]
})
def analyze_store(orders:pd.DataFrame, items:pd.DataFrame):
    items["revenue"]=items["quantity"] * items["unit_price"]
    items=items.merge(orders,on="order_id")
    delivered = items[items["status"]=="DELIVERED"]
    total_revenue = delivered.groupby("order_id")["revenue"].sum()
    avg_delivered = round(total_revenue.mean(),2)
    customer_revenue=delivered.groupby("customer")["revenue"].sum()
    return {
        "average_order_value ":avg_delivered,
        "customer_revenue":customer_revenue
        
    }

print(analyze_store(orders,items))