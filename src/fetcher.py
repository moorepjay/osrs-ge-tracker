'''
OSRS GE Price Fetcher.
Hanldes API calls to the OSRS Wiki prices API
'''
import requests
from typing import Optional

# API configuration
API_BASE_URL = "https://prices.runescape.wiki/api/v1/osrs"
LATEST_ENDPOINT = f"{API_BASE_URL}/latest"
USER_AGENT = "OSRS GE Tracker - Preston Moore (GitHub: moorepjay)"

def fetch_latest_prices() -> Optional[dict]:
    """
    Fetch latest prices for all items from OSRS Wiki API.

    :return: Price data for all items, None if request fails
    :rtype: dict | None
    """
    try:
        headers = {"User-Agent": USER_AGENT}
        response = requests.get(LATEST_ENDPOINT, headers=headers, timeout=10)
        # Raise error for bad status codes
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching prices: {e}")
        return None

def get_item_price(item_id: int) -> str:
    """
    Get price data for a specific item.

    Args:
        item_id: The OSRS item ID to fetch

    Returns:
        dict: Price data for the provided item_id. On None, returns not found message.
    """
    prices = fetch_latest_prices()

    if not prices:
        return None

    item_data = prices.get('data', {}).get(str(item_id))
    return item_data



if __name__ == "__main__":
    print("Testing OSRS GE Fetcher...")
    print("-" * 50)

    # Test 1: Fetch all prices
    print("\n[Test 1] Fetching all prices...")
    prices = fetch_latest_prices()
    if prices:
        item_count = len(prices['data'])
        print(f"successfully fetched {item_count} items")
    else:
        print("Failed to fetch prices")
        exit(1)

    # Test 2: Getspecific item (Cannonball = ID 2)
    print("\n[Test 2] Fetching Cannonball (ID 2)...")
    cannonball = get_item_price(2)
    if cannonball:
        print(f"Cannonball data: {cannonball}")
    else:
        print("Failed to fetch cannonball")

    # Test 3: invalid item
    print("\n[Test 3] Fetching invalid item (ID 99999999)")
    invalid = get_item_price(99999999)
    if invalid is None:
        print("Correctly returned None for invalid item")
    else:
        print("Should have returned None")

    print("\n" + "-" * 50)
    print("All tests complete!")
