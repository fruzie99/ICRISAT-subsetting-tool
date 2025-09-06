#!/usr/bin/env python3
"""
Simple test to verify the fix works
"""

from code import extract_traits_with_ranges

def test_simple():
    # Test the problematic query that was causing the error
    query = "give sorghum with humidity atleast 20 and rainfall minimum 300 and max 1100"
    print(f"Testing query: {query}")
    
    try:
        result = extract_traits_with_ranges(query)
        print(f"Result: {result}")
        print("✓ Test passed - no error occurred")
    except Exception as e:
        print(f"✗ Test failed with error: {e}")

if __name__ == "__main__":
    test_simple()

