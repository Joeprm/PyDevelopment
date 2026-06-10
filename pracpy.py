msg ='This is the body test'
print(f'This is the body msg {msg}')
# Storing the car sales data in a variable named 'car_sales_data'
car_sales_data = [
    {
        "make/model": "Civic",
        "brand": "Honda",
        "year": 2023,
        "color": "Silver",
        "sales person": "Alice Smith",
        "date of sale": "2026-03-02",
        "price": 24500
    },
    {
        "make/model": "F-150",
        "brand": "Ford",
        "year": 2024,
        "color": "Black",
        "sales person": "Bob Jones",
        "date of sale": "2026-03-15",
        "price": 48000
    },
    {
        "make/model": "Model 3",
        "brand": "Tesla",
        "year": 2023,
        "color": "White",
        "sales person": "Alice Smith",
        "date of sale": "2026-03-28",
        "price": 39990
    },
    {
        "make/model": "Camry",
        "brand": "Toyota",
        "year": 2022,
        "color": "Blue",
        "sales person": "Charlie Brown",
        "date of sale": "2026-04-05",
        "price": 26000
    },
    {
        "make/model": "Mustang",
        "brand": "Ford",
        "year": 2021,
        "color": "Red",
        "sales person": "Bob Jones",
        "date of sale": "2026-04-12",
        "price": 35500
    },
    {
        "make/model": "RAV4",
        "brand": "Toyota",
        "year": 2024,
        "color": "Grey",
        "sales person": "Diana Prince",
        "date of sale": "2026-04-19",
        "price": 32000
    },
    {
        "make/model": "Accord",
        "brand": "Honda",
        "year": 2023,
        "color": "White",
        "sales person": "Charlie Brown",
        "date of sale": "2026-04-25",
        "price": 28200
    },
    {
        "make/model": "Explorer",
        "brand": "Ford",
        "year": 2023,
        "color": "Blue",
        "sales person": "Bob Jones",
        "date of sale": "2026-05-02",
        "price": 42000
    },
    {
        "make/model": "Corolla",
        "brand": "Toyota",
        "year": 2022,
        "color": "Silver",
        "sales person": "Diana Prince",
        "date of sale": "2026-05-03",
        "price": 22000
    },
    {
        "make/model": "Model Y",
        "brand": "Tesla",
        "year": 2024,
        "color": "Grey",
        "sales person": "Alice Smith",
        "date of sale": "2026-05-07",
        "price": 44990
    },
    {
        "make/model": "CR-V",
        "brand": "Honda",
        "year": 2024,
        "color": "Red",
        "sales person": "Charlie Brown",
        "date of sale": "2026-05-10",
        "price": 31500
    },
    {
        "make/model": "Tundra",
        "brand": "Toyota",
        "year": 2023,
        "color": "Black",
        "sales person": "Diana Prince",
        "date of sale": "2026-05-12",
        "price": 55000
    },
    {
        "make/model": "Escape",
        "brand": "Ford",
        "year": 2022,
        "color": "White",
        "sales person": "Bob Jones",
        "date of sale": "2026-05-14",
        "price": 27500
    },
    {
        "make/model": "Pilot",
        "brand": "Honda",
        "year": 2023,
        "color": "Blue",
        "sales person": "Charlie Brown",
        "date of sale": "2026-05-15",
        "price": 43000
    },
    {
        "make/model": "Model S",
        "brand": "Tesla",
        "year": 2023,
        "color": "Black",
        "sales person": "Alice Smith",
        "date of sale": "2026-05-16",
        "price": 74990
    }
]

def salesperson(car_sales_data):
    print(f'size fo the array is: {len(car_sales_data)}')
    for sp in car_sales_data:
        print(sp['sales person'])



# Quick example: Print the total number of records
print(f"Loaded {len(car_sales_data)} sales records.")
salesperson(car_sales_data)