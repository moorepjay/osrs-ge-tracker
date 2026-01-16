# OSRS Grand Exchange Price Tracker

A Python-based data collection and analysis tool for tracking Old School RuneScape (OSRS) Grand Exchange prices over time.

## Overview

This project fetches real-time item prices from the OSRS Wiki API, stores historical data in a SQLite database, and provides analysis capabilities for price trends and market patterns.

## Features

### Current (MVP)
- **API Client** (`fetcher.py`): Fetches latest prices for all GE items via OSRS Wiki API
- **Error Handling**: Graceful failure handling for network issues and malformed responses
- **Item Lookup**: Query specific item prices by item ID
- **Safe Dictionary Access**: Robust handling of missing keys and edge cases

### Planned
- Historical price tracking in SQLite database
- Price trend analysis and visualization
- Arbitrage opportunity detection
- Item name → ID mapping
- Response caching with TTL
- Logging and observability

## Project Structure

```
osrs-ge-tracker/
├── src/
│   ├── __init__.py
│   ├── fetcher.py       # API client for OSRS Wiki prices
│   ├── database.py      # (Coming soon) SQLite storage layer
│   ├── analyzer.py      # (Coming soon) Price analysis
│   └── main.py          # (Coming soon) CLI interface
├── data/                # SQLite database storage
├── tests/               # Unit tests
├── requirements.txt     # Python dependencies
└── README.md
```

## Installation

### Prerequisites
- Python 3.11+
- pip

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/moorepjay/osrs-ge-tracker.git
   cd osrs-ge-tracker
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv

   # Windows
   .\venv\Scripts\activate

   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Fetch All Prices

```python
from src.fetcher import fetch_latest_prices

prices = fetch_latest_prices()
if prices:
    print(f"Fetched {len(prices['data'])} items")
```

### Get Specific Item Price

```python
from src.fetcher import get_item_price

# Fetch Cannonball (item ID 2)
cannonball = get_item_price(2)
if cannonball:
    print(f"High: {cannonball['high']}, Low: {cannonball['low']}")
```

### Run Tests

```bash
python src/fetcher.py
```

## API Reference

### `fetch_latest_prices() -> Optional[dict]`

Fetches latest prices for all items from the OSRS Wiki API.

**Returns:**
- `dict`: Price data for all items, structured as `{"data": {item_id: {...}}}`
- `None`: If API request fails

**Example Response:**
```python
{
    "data": {
        "2": {
            "high": 223,
            "highTime": 1768597472,
            "low": 210,
            "lowTime": 1768597471
        },
        "554": {
            "high": 5,
            "low": 4,
            ...
        }
    }
}
```

### `get_item_price(item_id: int) -> Optional[dict]`

Retrieves price data for a specific item.

**Parameters:**
- `item_id` (int): The OSRS item ID to fetch

**Returns:**
- `dict`: Price data for the item (high, low, timestamps)
- `None`: If item not found or request fails

**Example:**
```python
item = get_item_price(2)
# Returns: {'high': 223, 'highTime': 1768597472, 'low': 210, 'lowTime': 1768597471}
```

## Design Decisions

### Why Two Functions?

- `fetch_latest_prices()`: Gets all items (base API call)
- `get_item_price()`: Filters for specific item (reuses base call)

**Rationale:** The OSRS Wiki API returns all items in one call. Separating concerns allows both bulk access and filtered queries while following DRY principles.

### Error Handling Strategy

- **try/except in API calls**: Catches network failures and bad responses
- **Guard clauses**: Early returns for None checks, avoiding nested logic
- **Safe dictionary access**: Uses `.get()` to prevent KeyError crashes
- **Returns None on failure**: Allows calling code to handle errors gracefully

### Why Optional[dict] Return Types?

Functions return `Optional[dict]` to explicitly indicate they may fail. This forces callers to handle the None case and makes the API contract clear.

## Technology Stack

- **Python 3.13**: Core language
- **requests**: HTTP client for API calls
- **SQLite**: (Planned) Local database for historical data
- **typing**: Type hints for code clarity

## Roadmap

- [ ] **Phase 1 (Complete)**: API client with error handling
- [ ] **Phase 2 (In Progress)**: SQLite database layer
- [ ] **Phase 3**: Price analysis and trend detection
- [ ] **Phase 4**: CLI interface and visualization
- [ ] **Phase 5**: Caching, logging, observability

## Contributing

This is a learning project. Feedback and suggestions welcome via issues!

## Data Source

Price data provided by the [OSRS Wiki API](https://oldschool.runescape.wiki/w/RuneScape:Real-time_Prices).

## License

MIT License - See LICENSE file for details

## Author

**Preston Moore**
GitHub: [@moorepjay](https://github.com/moorepjay)
LinkedIn: [linkedin.com/in/moorepreston](https://linkedin.com/in/moorepreston)

---

*Built as part of a portfolio project demonstrating data pipeline engineering, API integration, and Python best practices.*