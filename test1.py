# def Initiate_FBA_Inventory():
#     for response in FBA_API_Caller():
#         inventorySummary = response.get("payload").get("inventorySummaries")
#         arr = []
#         for data in inventorySummary:
#             arr.append((date.today(), data.get("asin"), data.get("sellerSku"), data.get("fnSku"), data.get("productName"), data.get("inventoryDetails").get("fulfillableQuantity"), data.get("inventoryDetails").get("inboundReceivingQuantity"), 0, data.get("inventoryDetails").get("reservedQuantity").get("totalReservedQuantity"), data.get("inventoryDetails").get("unfulfillableQuantity").get("totalUnfulfillableQuantity"), data.get("totalQuantity"), "FBA US","",""))