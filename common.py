
import csv
import os

os.makedirs("data", exist_ok=True)

products = [
    [1, "Dell Laptop", "Laptop for students", "Laptop", 55000, 10, 1],
    [2, "HP Laptop", "Laptop for office work", "Laptop", 48000, 8, 1],
    [3, "Lenovo Laptop", "Laptop for programming", "Laptop", 60000, 5, 1],
    [4, "Samsung Mobile", "Android smartphone", "Mobile", 25000, 15, 1],
    [5, "iPhone", "Apple smartphone", "Mobile", 70000, 6, 1],
    [6, "Mouse", "Wireless computer mouse", "Accessory", 800, 20, 1],
    [7, "Keyboard", "USB keyboard", "Accessory", 1200, 12, 1],
    [8, "Asus Laptop", "Gaming laptop", "Laptop", 59000, 4, 1],
    [9, "Tablet", "Android tablet", "Tablet", 18000, 7, 1],
    [10, "Monitor", "LED computer monitor", "Accessory", 15000, 9, 1],
    [11, "Acer Laptop", "Laptop for daily use", "Laptop", 45000, 11, 1],
    [12, "Headphones", "Wireless headphones", "Accessory", 3000, 0, 1],
    [13, "MSI Laptop", "Laptop for gaming", "Laptop", 58000, 3, 1],
    [14, "Lenovo ThinkPad", "Business laptop", "Laptop", 52000, 6, 1],
    [15, "Smart Watch", "Fitness smart watch", "Wearable", 5000, 10, 1],
    [16, "Camera", "Digital camera", "Camera", 40000, 2, 1],
    [17, "Printer", "Wireless printer", "Accessory", 12000, 0, 1],
    [18, "HP Pavilion", "Laptop for home use", "Laptop", 57000, 5, 1],
    [19, "Speaker", "Bluetooth speaker", "Accessory", 2500, 8, 1],
    [20, "Power Bank", "Portable power bank", "Accessory", 1500, 14, 1]
]

with open("data/products.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "title", "description", "category", "price", "stock", "version"])
    writer.writerows(products)

print("Product data created successfully!")
print("Total products:", len(products))
