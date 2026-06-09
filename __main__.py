from .API_Caller import Initiate_FBA_Inventory,APA_API_Caller,Tactical_API_Caller
from .accessTokenGetter import Get_Notification_Url
import requests

if(__name__ == "__main__"):
    print("initialized")
    url = Get_Notification_Url()
    requests.get(f"{url}?wname=All Warehouse Script&status=success&detail=completed successfully")
    try:
        print("Initiated FBA US API Caller")
        Initiate_FBA_Inventory("ATVPDKIKX0DER","FBA US")
        requests.get(f"{url}?wname=FBA US&status=success&detail=completed successfully")
    except Exception as e:
        requests.get(f"{url}?wname=FBA US&status=Failed&detail=API or Other Reason for Fail")
        
    try:
        print("Initiated FBA CA API Caller")
        Initiate_FBA_Inventory("A2EUQ1WTGCTBG2","FBA CA")
        requests.get(f"{url}?wname=FBA US&status=success&detail=completed successfully")
    except Exception as e:
        requests.get(f"{url}?wname=FBA US&status=Failed&detail=API or Other Reason for Fail")

    try:
        print("Initiated FBA MX API Caller")
        Initiate_FBA_Inventory("A1AM78C64UM0Y8","FBA MX")
        requests.get(f"{url}?wname=FBA US&status=success&detail=completed successfully")
    except Exception as e:
        requests.get(f"{url}?wname=FBA US&status=Failed&detail=API or Other Reason for Fail")

    try:
        print("Initiated APA API Caller")
        APA_API_Caller()
        requests.get(f"{url}?wname=FBA US&status=success&detail=completed successfully")
    except Exception as e:
        requests.get(f"{url}?wname=FBA US&status=Failed&detail=API or Other Reason for Fail")

    try:
        print("Initiated Tactical API Caller")
        Tactical_API_Caller()
        requests.get(f"{url}?wname=FBA US&status=success&detail=completed successfully")
    except Exception as e:
        requests.get(f"{url}?wname=FBA US&status=Failed&detail=API or Other Reason for Fail")

    # print("Initiated FBA CA API Caller")
    # Initiate_FBA_Inventory("A2EUQ1WTGCTBG2","FBA CA")
    # print("Initiated FBA MX API Caller")
    # Initiate_FBA_Inventory("A1AM78C64UM0Y8","FBA MX")
    # print("Initiated APA API Caller")
    # APA_API_Caller()
    # print("Initiated Tactical API Caller")
    # Tactical_API_Caller()