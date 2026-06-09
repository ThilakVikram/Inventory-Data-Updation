from .accessTokenGetter import FBA_Access_Token,Tactical_Access_Token,APA_Access_Token
from .warehousestockmodel import WarehouseStockModel
from datetime import date
import re

import os

import time
import requests
Access_Token_FBA = FBA_Access_Token()
Access_Token_Tactical = Tactical_Access_Token()
Access_Token_APA = APA_Access_Token()
nextToken = None

def FBA_API():
    nextToken = None
    url = f"https://sellingpartnerapi-na.amazon.com/fba/inventory/v1/summaries?details=true&granularityType=Marketplace&granularityId=ATVPDKIKX0DER&marketplaceIds=ATVPDKIKX0DER&nextToken={"" if nextToken == None else nextToken}"
    

def FBA_API_Caller(marketplaceIds):
    trip = False
    nextToken = None
    requestMade = 0
    while(trip == False):
        time.sleep(0.5)
        url = f"https://sellingpartnerapi-na.amazon.com/fba/inventory/v1/summaries?details=true&granularityType=Marketplace&granularityId={marketplaceIds}&marketplaceIds={marketplaceIds}&nextToken={"" if nextToken == None else nextToken}"
        headers = {
            "x-amz-access-token":FBA_Access_Token()
        }
        response = requests.get(url,headers=headers)
        print("Request Made with Response Code : "+str(response.status_code))
        if(response.status_code == 200):
            json = response.json()
            if(json.get("pagination")):
                nextToken = json.get("pagination").get("nextToken")
            else:
                nextToken = None
            requestMade += 1
            print(f"Requests Made : {requestMade} with Next Token {nextToken}")
            if(nextToken):
                nextToken = nextToken
                yield response.json()
            else:
                yield response.json()
                trip = True
                break
        else:
            time.sleep(1)
    
# def Initiate_FBA_Inventory():
#     for response in FBA_API_Caller():
#         inventorySummary = response.get("payload").get("inventorySummaries")
#         arr = []
#         for data in inventorySummary:
#             arr.append((date.today(), data.get("asin"), data.get("sellerSku"), fnsku, item_name, quantity, inbound_quantity, outbound_quantity, reviewing_quantity, damaged_quantity, overall_quantity, warehouse,warehouse_id,unstructured_name,))
#             WarehouseStockModel(
#                 updated_date=date.today(),
#                 asin=data.get("asin"),
#                 damaged_quantity=data.get("inventoryDetails").get("unfulfillableQuantity").get("totalUnfulfillableQuantity"),
#                 inbound_quantity=data.get("inventoryDetails").get("inboundReceivingQuantity"),
#                 item_name=data.get("productName"),
#                 outbound_quantity=0,
#                 overall_quantity=data.get("totalQuantity"),
#                 quantity=data.get("inventoryDetails").get("fulfillableQuantity"),
#                 reviewing_quantity=data.get("inventoryDetails").get("reservedQuantity").get("totalReservedQuantity"),
#                 sku=data.get("sellerSku"),
#                 warehouse="FBA US",
#                 fnsku=data.get("fnSku"),
#                 warehouse_id="",
#                 unstructured_name = ""
#             )
def Initiate_FBA_Inventory(marketplaceIds,warehouse):
    for response in FBA_API_Caller(marketplaceIds):
        inventorySummary = response.get("payload").get("inventorySummaries")
        arr = []
        for data in inventorySummary:
            arr.append((date.today(), data.get("asin"), data.get("sellerSku"), data.get("fnSku"), data.get("productName"), data.get("inventoryDetails").get("fulfillableQuantity"), data.get("inventoryDetails").get("inboundReceivingQuantity"), 0, data.get("inventoryDetails").get("reservedQuantity").get("totalReservedQuantity"), data.get("inventoryDetails").get("unfulfillableQuantity").get("totalUnfulfillableQuantity"), data.get("totalQuantity"), warehouse,"",""))
        WarehouseStockModel(arr)
        


def APA_API_Caller():
    page = 1
    pageSize = 100
    access_token = APA_Access_Token()
    trip = False
    while trip == False:
        url = f"https://open.shipout.com/api/open-api/oms/stock/list?curPageNo={page}&pageSize={pageSize}"
        headers = {
            "Authorization":f"bearer {access_token}"
        }
        response = requests.get(url,headers=headers)
        print(access_token)
        data = response.json().get("data")
        length = int(data.get("total"))
        trip = (length - (page * pageSize)) < 0
        page += 1
        if(response.status_code == 200):
            records = data.get("records")
            arr1 = []
            for record in records:
                arr1.append((
                    date.today(),
                    "",                              # asin
                    "",                              # sku
                    record.get("omsSku"),            # fnsku
                    record.get("skuNameEN"),         # item_name
                    record.get("standardQuantity"),  # quantity
                    record.get("inboundingQuantity"),# inbound_quantity
                    record.get("outboundingQuantity"),# outbound_quantity
                    0,                               # reviewing_quantity
                    record.get("brokenQuantity"),    # damaged_quantity
                    record.get("availableQuantity"), # overall_quantity
                    "APA US",                        # warehouse
                    record.get("warehouseId"),       # warehouse_id
                    ""                               # unstructured_name
                ))
            # print(arr1)
            print("Printed")
            WarehouseStockModel(arr1)
        else:
            time.sleep(1)


def Tactical_API_Caller():
    access_token = Tactical_Access_Token()
    print(access_token)
    headers = {
        "Authorization":f"bearer {access_token}",
        "Content-Type":"application/json"
    }
    body = {
    "From":str(date.today()),
    "TO":str(date.today())
}
    print(body)
    url = "https://prod2.tacticalwarehousing.com/API/InventoryCount/"
    response = requests.post(url,headers=headers,json=body)
    if(response.status_code == 200):
        data = response.json().get("response")
        if(data):
            records = data.get("Body")
            arr1 = []
            for record in records:
                asinreg = r"[B][0-9A-Z]{9}"
                fnskureg = r"[X][0-9A-Z]{9}"
                asin_search = re.search(asinreg,record.get("SKU").upper())
                fnsku_search = re.search(fnskureg,record.get("SKU").upper())
                asin = ""
                fnsku = ""
                if(asin_search):
                    asin_v = asin_search.group()
                    if(len(asin_v) >= 10):
                        asin = asin_v.upper()
                if(fnsku_search):
                    fnsku_v = fnsku_search.group()
                    if(len(fnsku_v) >= 10):
                        fnsku = fnsku_v.upper()
                arr1.append((
                    date.today(),                    # updated_date
                    asin,                            # asin
                    "",                              # sku
                    fnsku,                           # fnsku
                    "",                              # item_name
                    record.get("UnitCount"),         # quantity
                    record.get("Inbound"),           # inbound_quantity
                    record.get("Outbound"),          # outbound_quantity
                    record.get("working"),           # reviewing_quantity
                    0,                               # damaged_quantity
                    record.get("UnitCount"),         # overall_quantity
                    "Tactical US",                   # warehouse
                    "",                              # warehouse_id
                    record.get("SKU").upper()        # unstructured_name
                ))
            WarehouseStockModel(arr1)