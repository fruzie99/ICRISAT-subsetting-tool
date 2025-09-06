from code import extract_traits_with_ranges

# Test the specific problematic queries from the images
test_queries = [
    "give sorghum with rainfall 100 to 900mm and humidity 10 to 80%",
    "give chickpea with rainfall 400 to 900 and humidity 10 to 80",
    "give sorghum with temperature 10 to 40 and rainfall 100 to 900 mm"
]

print("Testing specific problematic queries:")
print("=" * 60)

for i, query in enumerate(test_queries, 1):
    print(f"\n--- Test {i} ---")
    print(f"Query: '{query}'")
    
    try:
        result = extract_traits_with_ranges(query)
        print(f"Result: {result}")
        
        # Check each trait
        if 'humidity' in result:
            humidity = result['humidity']
            print(f"  Humidity: min={humidity.get('min')}, max={humidity.get('max')}, unit={humidity.get('unit')}")
        
        if 'rainfall' in result:
            rain = result['rainfall']
            print(f"  Rainfall: min={rain.get('min')}, max={rain.get('max')}, unit={rain.get('unit')}")
        
        if 'temperature' in result:
            temp = result['temperature']
            print(f"  Temperature: min={temp.get('min')}, max={temp.get('max')}, unit={temp.get('unit')}")
        
        if 'crop' in result:
            print(f"  Crop: {result['crop']}")
            
    except Exception as e:
        print(f"Error parsing query: {e}")
        import traceback
        traceback.print_exc()
