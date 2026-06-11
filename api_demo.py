#!/usr/bin/env python3
"""
Python API & JSON Handling Demonstration Script
----------------------------------------------
This script demonstrates:
1. Fetching JSON data from an external REST API using the `requests` library.
2. Safe JSON parsing with error handling.
3. Filtering and searching through retrieved JSON structures.
4. Comprehensive HTTP and connection error handling.
"""

import sys
import json
import requests
from typing import List, Dict, Any, Optional

# Public mock REST API base URL
API_BASE_URL = "https://jsonplaceholder.typicode.com"

# Set a reasonable request timeout in seconds
REQUEST_TIMEOUT = 5.0

def fetch_posts(user_id: Optional[int] = None) -> List[Dict[str, Any]]:
    """
    Fetches blog posts from the API.
    Optionally filters by userId using query parameters.
    
    Args:
        user_id: Optional ID of the user to filter posts by.
        
    Returns:
        A list of dictionary objects representing posts.
    """
    url = f"{API_BASE_URL}/posts"
    params = {}
    if user_id is not None:
        params["userId"] = user_id

    print(f"\n[GET] Fetching data from: {url} " + (f"with params: {params}" if params else ""))
    
    try:
        # Perform the HTTP GET request
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        
        # Raise an HTTPError if the response code was 4xx or 5xx
        response.raise_for_status()
        
        # Parse response payload as JSON
        posts = response.json()
        print(f"--> Success! Fetched {len(posts)} posts. HTTP {response.status_code}")
        return posts
        
    except requests.exceptions.HTTPError as http_err:
        print(f"--> HTTP Error occurred: {http_err}")
        raise
    except requests.exceptions.ConnectionError as conn_err:
        print(f"--> Connection Error: Could not connect to API. Details: {conn_err}")
        raise
    except requests.exceptions.Timeout as timeout_err:
        print(f"--> Timeout Error: The request timed out. Details: {timeout_err}")
        raise
    except json.JSONDecodeError as json_err:
        print(f"--> JSON Parsing Error: Failed to parse response as JSON. Details: {json_err}")
        raise
    except requests.exceptions.RequestException as req_err:
        print(f"--> An unexpected network error occurred: {req_err}")
        raise


def search_posts(posts: List[Dict[str, Any]], keyword: str) -> List[Dict[str, Any]]:
    """
    Performs keyword substring search across the titles of fetched posts.
    
    Args:
        posts: The list of post dictionaries.
        keyword: The search query string.
        
    Returns:
        List of matching posts.
    """
    print(f"\n[SEARCH] Searching for keyword '{keyword}' in post titles...")
    keyword_lower = keyword.lower()
    
    # Filter using list comprehension (substring match, case-insensitive)
    results = [
        post for post in posts
        if keyword_lower in post.get("title", "").lower()
    ]
    
    print(f"--> Found {len(results)} matches.")
    return results


def demonstrate_error_handling():
    """
    Runs scenarios designed to trigger and demonstrate error handling paths.
    """
    print("\n" + "="*50)
    print("DEMONSTRATING ROBUST API ERROR HANDLING")
    print("="*50)

    # 1. Trigger HTTP Error (404 Not Found)
    invalid_url = f"{API_BASE_URL}/invalid-endpoint-path-12345"
    print(f"\n[ERROR DEMO 1] Accessing non-existent endpoint: {invalid_url}")
    try:
        res = requests.get(invalid_url, timeout=REQUEST_TIMEOUT)
        res.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print(f"--> Correctly caught HTTP Error! Status code: {e.response.status_code}")
        print(f"    Error Details: {e}")

    # 2. Trigger Connection Error (Invalid Domain)
    broken_domain = "https://this-domain-does-not-exist-at-all-xyz.com"
    print(f"\n[ERROR DEMO 2] Requesting invalid domain: {broken_domain}")
    try:
        requests.get(broken_domain, timeout=REQUEST_TIMEOUT)
    except requests.exceptions.ConnectionError as e:
        print(f"--> Correctly caught Connection Error!")
        print(f"    Error Details: {type(e).__name__} - Could not resolve or connect to host.")

    # 3. Trigger JSON Decoding Error
    print(f"\n[ERROR DEMO 3] Simulating invalid JSON response parsing...")
    html_content = "<html><body>Not JSON Content</body></html>"
    try:
        # Simulating requests response.json() call on plain HTML text
        # We manually invoke json.loads on non-json string to show the parsing catch
        json.loads(html_content)
    except json.JSONDecodeError as e:
        print(f"--> Correctly caught JSONDecodeError!")
        print(f"    Error Details: {e}")


def main():
    print("="*60)
    print("   Python API & JSON Handling Workshop: JSONPlaceholder")
    print("="*60)
    
    try:
        # Step 1: Fetch all posts
        all_posts = fetch_posts()
        
        # Display sample data from first post
        if all_posts:
            sample_post = all_posts[0]
            print("\n[SAMPLE DATA] Structure of a Single Post:")
            print(json.dumps(sample_post, indent=4))
        
        # Step 2: Fetch filtered posts (Filter by userId = 3)
        user_3_posts = fetch_posts(user_id=3)
        print(f"\n[FILTERED RESULTS] User 3 has {len(user_3_posts)} posts.")
        for post in user_3_posts[:2]:  # Show first 2
            print(f" - [ID {post['id']}] Title: {post['title']}")
            
        # Step 3: Search within all posts for a keyword
        keyword = "dolor"
        matching_posts = search_posts(all_posts, keyword)
        for post in matching_posts[:3]:  # Show top 3 matches
            print(f" - [ID {post['id']}] Title: {post['title']}")
            
    except Exception as e:
        print(f"Main execution block failed: {e}")
        
    # Step 4: Run error handling demonstrations
    demonstrate_error_handling()


if __name__ == "__main__":
    main()
