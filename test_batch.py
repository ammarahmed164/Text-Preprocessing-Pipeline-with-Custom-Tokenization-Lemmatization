"""
Test script for batch processing sample CSV
"""
from preprocessing import TextPreprocessor
import csv
import os

# Initialize preprocessor
preprocessor = TextPreprocessor(enable_stemming=True)

# Read sample CSV
csv_path = os.path.join(os.path.dirname(__file__), 'sample.csv')
texts = []

with open(csv_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        texts.append(row['text'])

print(f"📊 Processing {len(texts)} texts from sample.csv\n")

# Process and display results
for i, text in enumerate(texts, 1):
    result, steps = preprocessor.preprocess(text, return_steps=True)
    print(f"{i}. Original: {text}")
    print(f"   Processed: {result}")
    print(f"   Tokens: {len(result)}\n")

# Save processed results
output_path = csv_path.replace('.csv', '_processed.csv')
with open(output_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['original_text', 'processed_tokens', 'token_count'])
    for text in texts:
        result = preprocessor.preprocess(text)
        writer.writerow([text, ' '.join(result), len(result)])

print(f"✅ Results saved to: {output_path}")
