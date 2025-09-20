import os
from dotenv import load_dotenv

load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

def openai_auth():

    if api_key and api_key.startswith('sk-proj-') and len(api_key)>10:
        print("API key looks good so far... \n\n")
    else:
        print("There might be a problem with your API key? Please visit the troubleshooting notebook!")
    