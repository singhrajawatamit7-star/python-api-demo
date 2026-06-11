import unittest
from unittest.mock import patch, MagicMock
import requests
import json

# Import functions from api_demo module
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import api_demo


class TestApiDemo(unittest.TestCase):

    def setUp(self):
        # Sample mock data
        self.mock_posts = [
            {
                "userId": 1,
                "id": 1,
                "title": "sunt aut facere repellat",
                "body": "quia et suscipit"
            },
            {
                "userId": 2,
                "id": 2,
                "title": "qui est esse dolor",
                "body": "est rerum tempore"
            },
            {
                "userId": 1,
                "id": 3,
                "title": "ea molestias quasi",
                "body": "et iusto sed"
            }
        ]

    @patch('requests.get')
    def test_fetch_posts_success(self, mock_get):
        # Configure mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = self.mock_posts
        mock_get.return_value = mock_response

        # Execute
        posts = api_demo.fetch_posts()

        # Assertions
        self.assertEqual(len(posts), 3)
        self.assertEqual(posts[0]['title'], "sunt aut facere repellat")
        mock_get.assert_called_once_with(f"{api_demo.API_BASE_URL}/posts", params={}, timeout=5.0)

    @patch('requests.get')
    def test_fetch_posts_with_filter(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [self.mock_posts[0], self.mock_posts[2]]
        mock_get.return_value = mock_response

        # Execute
        posts = api_demo.fetch_posts(user_id=1)

        # Assertions
        self.assertEqual(len(posts), 2)
        mock_get.assert_called_once_with(f"{api_demo.API_BASE_URL}/posts", params={"userId": 1}, timeout=5.0)

    def test_search_posts(self):
        # Test in-memory keyword search function
        results = api_demo.search_posts(self.mock_posts, "dolor")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['id'], 2)

        results_empty = api_demo.search_posts(self.mock_posts, "nonexistent-keyword")
        self.assertEqual(len(results_empty), 0)

    @patch('requests.get')
    def test_fetch_posts_http_error(self, mock_get):
        # Configure mock response to raise an HTTPError
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("404 Client Error")
        mock_get.return_value = mock_response

        # Assert raise HTTPError
        with self.assertRaises(requests.exceptions.HTTPError):
            api_demo.fetch_posts()

    @patch('requests.get')
    def test_fetch_posts_connection_error(self, mock_get):
        # Configure mock to raise ConnectionError
        mock_get.side_effect = requests.exceptions.ConnectionError("Connection failed")

        # Assert raise ConnectionError
        with self.assertRaises(requests.exceptions.ConnectionError):
            api_demo.fetch_posts()


if __name__ == '__main__':
    unittest.main()
