#!/usr/bin/env python3
"""
Comprehensive test to debug the parsing logic
"""

from code import extract_traits_with_ranges, extract_numbers_with_keywords

def test_comprehensive():
    # Test the problematic query
    query = "give sorghum with humidity atleast 20 and rainfall minimum 300 and max 1100"
    print(f"Query: {query}")
    print("-" * 60)
    
    # First, let's see what numbers are being extracted
    numbers = extract_numbers_with_keywords(query)
    print("Extracted numbers with keywords:")
    for num in numbers:
        print(f"  Number: {num['number']}, Keyword: {num['keyword']}, Unit: '{num['unit']}', Position: {num['position']}")
    
    print("\n" + "-" * 60)
    
    # Now test the full parsing
    try:
        result = extract_traits_with_ranges(query)
        print("Final result:")
        for trait, values in result.items():
            if isinstance(values, dict):
                print(f"  {trait}: min={values['min']}, max={values['max']}, unit='{values['unit']}'")
            else:
                print(f"  {trait}: {values}")
        
        # Check if humidity is missing
        if "humidity" not in result:
            print("\n  ❌ Humidity not found in result!")
            print("  Query contains 'humidity':", "humidity" in query.lower())
            print("  Query contains 'atleast':", "atleast" in query.lower())
        
        print("✓ Test passed - no error occurred")
    except Exception as e:
        print(f"✗ Test failed with error: {e}")

if __name__ == "__main__":
    test_comprehensive()
