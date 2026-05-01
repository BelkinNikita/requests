# tested with Flask server

import requests
from typing import Dict, Any, Optional

# ---------------- BASE CONFIG ----------------
BASE_URL = "http://127.0.0.1:5000/api"
TIMEOUT = 5

# ---------------- BASIC REQUESTS ----------------

# GET all items
def get_items():
    response = requests.get(f"{BASE_URL}/items", timeout=TIMEOUT)
    return response.json()  # convert JSON → Python


# GET single item
def get_item(item_id: int):
    response = requests.get(f"{BASE_URL}/items/{item_id}", timeout=TIMEOUT)
    if response.status_code == 404:
        return None
    return response.json()


# ---------------- CREATE (POST) ----------------
def create_item(name: str) -> Dict[str, Any]:
    data = {"name": name}
    response = requests.post(
        f"{BASE_URL}/items",
        json=data,              # auto converts to JSON
        timeout=TIMEOUT
    )
    return response.json()


# ---------------- UPDATE (PUT) ----------------
def update_item(item_id: int, name: str) -> Dict[str, Any]:
    data = {"name": name}
    response = requests.put(
        f"{BASE_URL}/items/{item_id}",
        json=data,
        timeout=TIMEOUT
    )
    return response.json()


# ---------------- DELETE ----------------
def delete_item(item_id: int) -> Dict[str, Any]:
    response = requests.delete(
        f"{BASE_URL}/items/{item_id}",
        timeout=TIMEOUT
    )
    return response.json()


# ---------------- HEADERS / AUTH ----------------
def get_with_headers():
    headers = {
        "Authorization": "Bearer TOKEN_EXAMPLE",
        "Custom-Header": "Value"
    }
    response = requests.get(
        f"{BASE_URL}/items",
        headers=headers
    )
    return response.json()


# ---------------- PARAMS (QUERY STRING) ----------------
def get_with_params():
    params = {
        "limit": 10,
        "page": 1
    }
    response = requests.get(
        f"{BASE_URL}/items",
        params=params  # ?limit=10&page=1
    )
    return response.json()


# ---------------- ERROR HANDLING ----------------
def safe_get_item(item_id: int) -> Optional[Dict[str, Any]]:
    try:
        response = requests.get(f"{BASE_URL}/items/{item_id}", timeout=TIMEOUT)
        response.raise_for_status()  # raises error if 4xx/5xx
        return response.json()
    except requests.exceptions.HTTPError as e:
        print("HTTP error:", e)
    except requests.exceptions.ConnectionError:
        print("Connection failed")
    except requests.exceptions.Timeout:
        print("Request timed out")
    return None


# ---------------- SESSION (PERSISTENT CONNECTION) ----------------
def session_example():
    with requests.Session() as session:
        session.headers.update({"User-Agent": "MyApp"})
        res1 = session.get(f"{BASE_URL}/items")
        res2 = session.get(f"{BASE_URL}/items/1")
        return res1.json(), res2.json()


# ---------------- FILE UPLOAD ----------------
def upload_file(filepath: str):
    with open(filepath, "rb") as f:
        files = {"file": f}
        response = requests.post(
            f"{BASE_URL}/upload",
            files=files
        )
    return response.json()


# ---------------- MAIN (TEST) ----------------
if __name__ == "__main__":
    print("All items:", get_items())
    new_item = create_item("Test Item")
    print("Created:", new_item)
    updated = update_item(new_item["id"], "Updated Name")
    print("Updated:", updated)
    print("Single item:", get_item(new_item["id"]))
    print("Delete:", delete_item(new_item["id"]))