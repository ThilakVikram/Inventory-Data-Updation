import mysql.connector


def WarehouseStockModel(updated_date, asin, sku, fnsku, item_name, quantity, inbound_quantity, outbound_quantity, reviewing_quantity, damaged_quantity, overall_quantity, warehouse):
    conn = mysql.connector.connect(
        host="43.205.90.46",
        user="PowerBI_Team",
        password="NewPassword123!",
        database="PowerBI_DB"
    )

    cursor = conn.cursor()

    sql = """
    INSERT INTO warehousestock (updated_date, asin, sku, fnsku, item_name, quantity, inbound_quantity, outbound_quantity, reviewing_quantity, damaged_quantity, overall_quantity, warehouse)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    values = (updated_date, asin, sku, fnsku, item_name, quantity, inbound_quantity, outbound_quantity, reviewing_quantity, damaged_quantity, overall_quantity, warehouse)

    cursor.execute(sql, values)

    conn.commit()

    print("Data inserted successfully")

    cursor.close()
    conn.close()
