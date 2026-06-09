import mysql.connector
import time
from datetime import date

def WarehouseStockModel(arrTuple):
    try:
        conn = mysql.connector.connect(
           # host="43.205.90.46",
            host ="localhost",  
            user="zoho",
            password="zoho@123",
            database="PowerBI_DB"
        )

        cursor = conn.cursor()

        sql = """
        INSERT INTO WarehouseStock (updated_date, asin, sku, fnsku, item_name, quantity, inbound_quantity, outbound_quantity, reviewing_quantity, damaged_quantity, overall_quantity, warehouse,warehouse_id,unstructured_name)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """
        values = arrTuple

        cursor.executemany(sql, values)

        conn.commit()

        print("Data inserted successfully")

        cursor.close()
        conn.close()
    except Exception as e:
        time.sleep(3)
        print("SQL Error Occured")
        print(e)
        WarehouseStockModel(arrTuple)
