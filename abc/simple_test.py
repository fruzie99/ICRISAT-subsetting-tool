#!/usr/bin/env python3

from code import extract_traits_with_ranges

query = "give sorghum with humidity atleast 20 and rainfall minimum 300 and max 1100"
result = extract_traits_with_ranges(query)

print("Result:", result)
print("Keys:", list(result.keys()))
if "humidity" in result:
    print("Humidity:", result["humidity"])
else:
    print("Humidity not found!")

