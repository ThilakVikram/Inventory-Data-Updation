import requests as fetch
from dotenv import load_dotenv
import os

load_dotenv() #loads .env file in my folder
    
def FBA_Access_Token():
    env = os.getenv
    FBA_US_REFRESH_TOKEN = env("FBA_US_REFRESH_TOKEN")
    FBA_CLIENT_ID = env("FBA_CLIENT_ID")
    FBA_CLIENT_SECRET = env("FBA_CLIENT_SECRET")
    URL = f"https://api.amazon.com/auth/o2/token?grant_type=refresh_token&refresh_token={FBA_US_REFRESH_TOKEN}&client_id={FBA_CLIENT_ID}&client_secret={FBA_CLIENT_SECRET}"
    headers = {
        "Content-Type":"application/x-www-form-urlencoded;charset=UTF-8"
    }
    
    response = fetch.post(URL,headers=headers)
    if(response.status_code == 200):
        return response.json().get("access_token")
    else:
        raise Exception({"Status_Code":response.status_code})
    
def Tactical_Access_Token():
    Tactical_Email = os.getenv("Tactical_Email")
    Tactical_Password = os.getenv("Tactical_Password")
    url = "https://prod2.tacticalwarehousing.com/AccountUser/Login"
    body = {
        "Email":f"{Tactical_Email}",
    "Password":f"{Tactical_Password}"
    }
    
    
    
    response = fetch.post(url,body)
    if(response.status_code == 200):
        return response.json().get("Token")
    else:
        raise Exception({"status_code":response.status_code})
    
def APA_Access_Token():
    return os.getenv("APA_Access_Token")

def Get_Notification_Url():
    return os.getenv("Notification_Url")
    