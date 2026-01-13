#!/usr/bin/env python3

import requests
import json

BASE_URL = "http://localhost:5000"

def test_health():
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        print(f"Health Check - Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Health check failed: {e}")

def test_get_tasks():
    try:
        response = requests.get(f"{BASE_URL}/api/tasks")
        print(f"\nGet Tasks - Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Tasks: {json.dumps(data, indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Get tasks failed: {e}")

def test_create_task():
    try:
        payload = {"title": "Test task from API"}
        response = requests.post(f"{BASE_URL}/api/tasks",
                               json=payload,
                               headers={"Content-Type": "application/json"})
        print(f"\nCreate Task - Status: {response.status_code}")
        if response.status_code == 201:
            data = response.json()
            print(f"Created: {json.dumps(data, indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Create task failed: {e}")

if __name__ == "__main__":
    print("Testing Nexus Web Application API...")
    test_health()
    test_get_tasks()
    test_create_task()
    print("\nAPI testing complete!")