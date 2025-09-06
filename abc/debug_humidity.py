#!/usr/bin/env python3
"""
Debug script to test humidity parsing specifically
"""

import spacy
from spacy.matcher import Matcher
import re

# Load SpaCy English model
nlp = spacy.load("en_core_web_sm")

# Initialize matcher
matcher = Matcher(nlp.vocab)

# Define trait keywords
trait_mapping = {
    "temperature": ["temperature", "temp"],
    "rainfall": ["rainfall", "precipitation"],
    "humidity": ["humidity", "humid"]
}

# Add matcher patterns for trait keywords
for trait, keywords in trait_mapping.items():
    for keyword in keywords:
        pattern = [{"LOWER": keyword.lower()}]
        matcher.add(trait, [pattern])

# Test query
query = "give sorghum with rainfall min 400 and max 900 and humidity 10 to 70"
print(f"Query: {query}")
print("=" * 60)

doc = nlp(query)
matches = matcher(doc)

print("SpaCy matches:")
for match_id, start, end in matches:
    trait_name = nlp.vocab.strings[match_id]
    span = doc[start:end]
    print(f"  {trait_name}: '{span.text}' at positions {start}-{end}")

print("\nDetailed analysis:")
for match_id, start, end in matches:
    trait_name = nlp.vocab.strings[match_id]
    span = doc[start:end]
    
    print(f"\n--- {trait_name.upper()} ---")
    print(f"Matched text: '{span.text}' at positions {start}-{end}")
    
    # Show context
    context_start = max(0, start-2)
    context_end = min(len(doc), end+6)
    context_tokens = doc[context_start:context_end]
    context_text = " ".join([token.text for token in context_tokens])
    
    print(f"Context window: {context_start}-{context_end}")
    print(f"Context text: '{context_text}'")
    
    # Show all tokens in context
    print("Tokens in context:")
    for i, token in enumerate(context_tokens):
        marker = ""
        if i == (start - context_start):
            marker = " <- START"
        elif i == (end - context_start - 1):
            marker = " <- END"
        print(f"  {i}: '{token.text}'{marker}")
    
    # Check for numbers in context
    numbers = re.findall(r'\d+', context_text)
    print(f"Numbers found in context: {numbers}")
    
    # Check for min/max keywords
    min_match = re.search(r'min\s+(\d+)', context_text, re.IGNORECASE)
    max_match = re.search(r'max\s+(\d+)', context_text, re.IGNORECASE)
    
    if min_match:
        print(f"Min value found: {min_match.group(1)}")
    if max_match:
        print(f"Max value found: {max_match.group(1)}")
    
    # Check for ranges
    range_match = re.search(r'(\d+)\s+to\s+(\d+)', context_text, re.IGNORECASE)
    if range_match:
        print(f"Range found: {range_match.group(1)} to {range_match.group(2)}")

