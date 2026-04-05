#!/usr/bin/env python3
"""Test twfood.cc API connection.

Verifies that the twfood.cc API is reachable and returns valid data.
No credentials required (public API).

Usage:
    python scripts/auth/test_connection.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from config.settings import BASE_URL


def check_connection():
    """Test API connectivity with a simple request."""
    import requests

    print(f"\nTesting connection to {BASE_URL}...")

    # Test 1: Fetch product item list
    url = f"{BASE_URL}/data/item.json"
    print(f"\n  [1] GET {url}")
    try:
        response = requests.get(url, timeout=15)
        print(f"      Status: {response.status_code}")
        if response.status_code == 200:
            items = response.json()
            print(f"      OK: Got {len(items)} product items.")
        else:
            print(f"      FAIL: Unexpected status code.")
            return False
    except Exception as e:
        print(f"      FAIL: {e}")
        return False

    # Test 2: Fetch daily trade data
    url = f"{BASE_URL}/api/FarmTradeSums"
    params = {"filter": '{"order":"day asc","where":{"itemCode":"LA1","day":{"gte":"2026/03/01"}}}'}
    print(f"\n  [2] GET {url} (LA1 daily trades)")
    try:
        response = requests.get(url, params=params, timeout=15)
        print(f"      Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"      OK: Got {len(data)} daily trade records.")
        else:
            print(f"      FAIL: Unexpected status code.")
            return False
    except Exception as e:
        print(f"      FAIL: {e}")
        return False

    return True


def main():
    print("=" * 50)
    print("MCP TWFood — Connection Test")
    print("=" * 50)
    print("\nNo credentials required (public API).")

    conn_ok = check_connection()
    if not conn_ok:
        print("\nConnection test failed.")
        sys.exit(1)

    print("\nAll checks passed. Ready to use.")


if __name__ == "__main__":
    main()
