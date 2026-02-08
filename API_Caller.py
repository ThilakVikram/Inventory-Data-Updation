from accessTokenGetter import FBA_Access_Token,Tactical_Access_Token,APA_Access_Token
import requests
Access_Token_FBA = FBA_Access_Token()
Access_Token_Tactical = Tactical_Access_Token()
Access_Token_APA = APA_Access_Token()
nextToken = None

def FBA_API():
    nextToken = None
    url = f"https://sellingpartnerapi-na.amazon.com/fba/inventory/v1/summaries?details=true&granularityType=Marketplace&granularityId=ATVPDKIKX0DER&marketplaceIds=ATVPDKIKX0DER&nextToken={"" if nextToken == None else nextToken}"
    

def FBA_API_Caller():
    url = f"https://sellingpartnerapi-na.amazon.com/fba/inventory/v1/summaries?details=true&granularityType=Marketplace&granularityId=ATVPDKIKX0DER&marketplaceIds=ATVPDKIKX0DER&nextToken={"" if nextToken == None else nextToken}"
    headers = {
        "x-amz-access-token":FBA_Access_Token()
    }
    response = requests.get(url,headers=headers)
    print(response.json())
    
    
FBA_API_Caller()