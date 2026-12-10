
import csv

total_revenue = 0
seen_rows = set()
cleaned_data = []

try:
    # Read the sales CSV file
    with open("sales.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            # Check for duplicate records
            row_key = tuple(row.values())

            if row_key in seen_rows:
                continue

            seen_rows.add(row_key)

            # Calculate revenue
            quantity = int(row["quantity"])
            price = float(row["price"])

            revenue = quantity * price
            total_revenue += revenue

            cleaned_data.append(row)

    # Create sales report
    with open("sales_report.txt", "w") as file:
        file.write("SALES REPORT\n")
        file.write("================\n")
        file.write(f"Total revenue: Rs. {total_revenue:,.2f}\n")
        file.write(f"Unique records: {len(cleaned_data)}\n")

    # Export cleaned CSV
    with open("cleaned_sales.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["product", "quantity", "price"]
        )

        writer.writeheader()
        writer.writerows(cleaned_data)

    print("Automation completed!")
    print("Total revenue:", total_revenue)
    print("Unique records:", len(cleaned_data))
    print("Cleaned CSV created successfully!")

except FileNotFoundError:
    print("sales.csv file not found!")

except ValueError:
    print("Invalid number in CSV file!")

except KeyError:
    print("CSV file is missing a required column!")
