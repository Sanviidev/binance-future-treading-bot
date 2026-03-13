from binance.client import Client
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

API_KEY = os.getenv('q5UmzfQojkepgGob9XhKORUKuk9jGEfZSBlLsyqJx8iqjFBJquDBASvbVDuPmTT6')
API_SECRET = os.getenv('7x4cKp1kYsFqYIFWqfrhGuJjW3ckLalsNfDFwTsdotiyAzwVCZsUb0oH27Jc0F5I')

# Binance Futures Testnet URL
TESTNET_URL = "https://testnet.binancefuture.com"


def get_client():
    """
    Create and return a Binance Futures client
    connected to the Testnet.
    """
    try:
        client = Client(API_KEY, API_SECRET)

        # Set Futures Testnet endpoint
        client.FUTURES_URL = TESTNET_URL

        return client

    except Exception as e:
        print("Error creating Binance client:", str(e))
        raise