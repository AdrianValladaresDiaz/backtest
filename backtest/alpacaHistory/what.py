from datetime import datetime
from alpaca.data.historical import CryptoHistoricalDataClient
from alpaca.data.requests import CryptoBarsRequest
from alpaca.data.timeframe import TimeFrame


def print_btc():
    # No keys required for crypto data
    client = CryptoHistoricalDataClient()

    # Creating request object
    request_params = CryptoBarsRequest(
    symbol_or_symbols=["BTC/USD"],
    timeframe=TimeFrame.Day,
    start=datetime(2022, 9, 1),
    end=datetime(2022, 9, 7)
    )
    btc_bars = client.get_crypto_bars(request_params)
    print(btc_bars)