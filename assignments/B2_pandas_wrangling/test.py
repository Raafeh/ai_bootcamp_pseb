import pandas as pd

orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5, 6],
    "status": ["Returned", "Delivered", "Returned",
               "Delivered", "Returned", "Delivered"]
})

items = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5, 6],
    "product_id": [101, 102, 101, 103, 102, 101],
    "quantity": [2, 1, 1, 3, 2, 1]
})

products = pd.DataFrame({
    "product_id": [101, 102, 103],
    "category": ["Electronics", "Furniture", "Electronics"]
})
def return_rate(orders:pd.DataFrame, items:pd.DataFrame, products:pd.DataFrame):
    lines = items.merge(orders,on="order_id")
    lines = lines.merge(products,on="product_id")
    returned = lines[lines["status"]=="Returned"]
    total = lines.groupby("category").size()
    return_size=returned.groupby("category").size()
    return_percentage=(return_size/total)*100
    return  return_percentage.sort_values().round(1)

print(return_rate(orders,items,products))