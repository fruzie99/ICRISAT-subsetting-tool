#!/usr/bin/env python3
"""
Test script to verify the updated parsing logic
"""

from code import extract_traits_with_ranges

# Test the humidity parsing
test_queries = [
    "give chickpea with humidity 10 to 60",
    "humidity 10 to 60",
    "humidity 10-60",
    "humidity 10 to 60 %",
    "temperature 20 to 30",
    "rainfall 500 to 1000 mm",
    # Test the problematic query with multiple parameters
    "give sorghum with rainfall min 400 and max 900 and humidity 10 to 70",
    "rainfall min 400 and max 900",
    "humidity min 20 and max 80",
    # Test the queries from the images
    "give sorghum with rainfall 100 to 900mm and humidity 10 to 80%",
    "give chickpea with rainfall 400 to 900 and humidity 10 to 80"
]

print("Testing query parsing:")
print("=" * 50)

for query in test_queries:
    result = extract_traits_with_ranges(query)
    print(f"\nQuery: '{query}'")
    print(f"Result: {result}")
    
    # Check humidity specifically
    if 'humidity' in result:
        humidity = result['humidity']
        print(f"  Humidity: min={humidity.get('min')}, max={humidity.get('max')}, unit={humidity.get('unit')}")
    
    # Check temperature specifically
    if 'temperature' in result:
        temp = result['temperature']
        print(f"  Temperature: min={temp.get('min')}, max={temp.get('max')}, unit={temp.get('unit')}")
    
    # Check rainfall specifically
    if 'rainfall' in result:
        rain = result['rainfall']
        print(f"  Rainfall: min={rain.get('min')}, max={rain.get('max')}, unit={rain.get('unit')}")
    
    # Check crop
    if 'crop' in result:
        print(f"  Crop: {result['crop']}")
