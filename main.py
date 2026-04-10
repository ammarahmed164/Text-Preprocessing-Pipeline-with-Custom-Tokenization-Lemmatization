"""
Main CLI Application for Text Preprocessing Pipeline
=====================================================
Provides an interactive menu system for:
1. Single text preprocessing
2. Batch processing from CSV
3. Comparison of raw vs processed text
"""

import os
import sys
import csv
import logging
from preprocessing import TextPreprocessor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def display_header():
    """Display application header"""
    print("\n" + "=" * 70)
    print("  TEXT PREPROCESSING PIPELINE")
    print("  Custom Tokenization & Lemmatization")
    print("=" * 70)


def display_menu():
    """Display main menu options"""
    print("\n📋 MAIN MENU:")
    print("-" * 40)
    print("1. 🔤 Process Single Text")
    print("2. 📊 Batch Process CSV File")
    print("3. 🔄 Compare Raw vs Processed Text")
    print("4. ⚙️  Configure Preprocessor")
    print("5. 📝 View Sample Output")
    print("6. 🚪 Exit")
    print("-" * 40)


def process_single_text(preprocessor):
    """
    Handle single text input from user and display processed output.
    Shows detailed step-by-step processing.
    """
    print("\n" + "=" * 70)
    print("🔤 SINGLE TEXT PROCESSING")
    print("=" * 70)
    
    text = input("\nEnter your sentence: ").strip()
    
    if not text:
        print("❌ Empty input! Please enter some text.")
        return
    
    print("\n⏳ Processing text...\n")
    
    # Process with detailed steps
    result, steps = preprocessor.preprocess(text, return_steps=True)
    
    # Display results
    print("📊 PROCESSING STEPS:")
    print("-" * 70)
    print(f"1️⃣  Original Text: {text}")
    print(f"2️⃣  Cleaned Text: {steps['cleaned_text']}")
    print(f"3️⃣  Tokens: {steps['tokenized']}")
    print(f"4️⃣  After Stopword Removal: {steps['stopwords_removed']}")
    print(f"5️⃣  Lemmatized: {steps['lemmatized']}")
    
    if 'stemmed' in steps:
        print(f"6️⃣  Stemmed: {steps['stemmed']}")
    
    print("-" * 70)
    print(f"\n✅ FINAL OUTPUT:")
    print(f"   {result}")
    print(f"\n📈 Statistics:")
    print(f"   Original words: {len(text.split())}")
    print(f"   Processed tokens: {len(result)}")
    print(f"   Words removed: {len(text.split()) - len(result)}")


def batch_process_csv(preprocessor):
    """
    Process a CSV file containing text data.
    Saves processed output to a new CSV file.
    """
    print("\n" + "=" * 70)
    print("📊 BATCH CSV PROCESSING")
    print("=" * 70)
    
    # Get file path
    file_path = input("\nEnter CSV file path (or press Enter for sample.csv): ").strip()
    if not file_path:
        file_path = os.path.join(os.path.dirname(__file__), 'sample.csv')
    
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        print("💡 Please provide a valid CSV file path.")
        return
    
    # Determine column to process
    print("\n📋 Available columns in CSV:")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            for i, header in enumerate(headers, 1):
                print(f"   {i}. {header}")
        
        col_choice = input(f"\nSelect column number (1-{len(headers)}) or name: ").strip()
        
        # Determine which column to use
        if col_choice.isdigit() and 1 <= int(col_choice) <= len(headers):
            target_column = headers[int(col_choice) - 1]
        else:
            target_column = col_choice
            if target_column not in headers:
                print(f"❌ Column '{target_column}' not found in CSV!")
                return
        
        # Read and process
        print("\n⏳ Processing CSV file...\n")
        
        results = []
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            texts = [row[target_column] for row in reader if row[target_column].strip()]
        
        processed_data = []
        for i, text in enumerate(texts):
            processed_tokens = preprocessor.preprocess(text)
            processed_data.append({
                'original_text': text,
                'processed_tokens': ' '.join(processed_tokens),
                'token_count': len(processed_tokens)
            })
            print(f"✓ Processed {i+1}/{len(texts)}: {text[:50]}...")
        
        # Save results
        output_path = file_path.replace('.csv', '_processed.csv')
        if output_path == file_path:
            output_path = file_path + '_processed.csv'
        
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['original_text', 'processed_tokens', 'token_count'])
            writer.writeheader()
            writer.writerows(processed_data)
        
        print(f"\n✅ Processing complete!")
        print(f"📁 Results saved to: {output_path}")
        print(f"📊 Total texts processed: {len(processed_data)}")
        
    except Exception as e:
        print(f"❌ Error processing CSV: {e}")
        logger.error(f"CSV processing error: {e}")


def compare_text(preprocessor):
    """
    Display detailed comparison between raw and processed text.
    """
    print("\n" + "=" * 70)
    print("🔄 RAW VS PROCESSED TEXT COMPARISON")
    print("=" * 70)
    
    text = input("\nEnter text to compare: ").strip()
    
    if not text:
        print("❌ Empty input!")
        return
    
    comparison = preprocessor.compare_raw_vs_processed(text)
    
    print("\n📊 COMPARISON RESULTS:")
    print("-" * 70)
    print(f"🔹 Raw Text:")
    print(f"   {comparison['raw_text']}")
    print(f"   Word count: {comparison['original_word_count']}")
    
    print(f"\n🔹 Processed Text:")
    print(f"   {comparison['processed_text']}")
    print(f"   Token count: {comparison['processed_word_count']}")
    
    print(f"\n📈 Reduction:")
    reduction = ((comparison['original_word_count'] - comparison['processed_word_count']) / 
                max(comparison['original_word_count'], 1)) * 100
    print(f"   Words removed: {comparison['original_word_count'] - comparison['processed_word_count']}")
    print(f"   Reduction: {reduction:.1f}%")
    print("-" * 70)


def configure_preprocessor():
    """
    Allow user to configure preprocessor settings.
    Returns configured preprocessor instance.
    """
    print("\n" + "=" * 70)
    print("⚙️  PREPROCESSOR CONFIGURATION")
    print("=" * 70)
    
    print("\n🔧 Options:")
    remove_numbers = input("Remove numbers? (y/n, default=y): ").strip().lower() != 'n'
    enable_stemming = input("Enable stemming? (y/n, default=n): ").strip().lower() == 'y'
    
    custom_sw = input("\nAdd custom stopwords? (comma-separated, or press Enter to skip): ").strip()
    custom_stopwords = [w.strip().lower() for w in custom_sw.split(',')] if custom_sw else None
    
    preprocessor = TextPreprocessor(
        remove_numbers=remove_numbers,
        custom_stopwords=custom_stopwords,
        enable_stemming=enable_stemming
    )
    
    print("\n✅ Preprocessor configured successfully!")
    return preprocessor


def show_sample_output():
    """Display sample preprocessing output"""
    print("\n" + "=" * 70)
    print("📝 SAMPLE OUTPUT")
    print("=" * 70)
    
    sample_text = "I am loving the new AI tools! They are running amazingly well."
    
    print(f"\n🔹 Input:")
    print(f"   {sample_text}")
    
    preprocessor = TextPreprocessor(enable_stemming=True)
    result, steps = preprocessor.preprocess(sample_text, return_steps=True)
    
    print(f"\n🔹 Output:")
    print(f"   {result}")
    
    print(f"\n🔹 Step-by-Step:")
    print(f"   1. Cleaned: {steps['cleaned_text']}")
    print(f"   2. Tokenized: {steps['tokenized']}")
    print(f"   3. Stopwords removed: {steps['stopwords_removed']}")
    print(f"   4. Lemmatized: {steps['lemmatized']}")
    print(f"   5. Stemmed: {steps['stemmed']}")
    print("=" * 70)


def main():
    """Main application loop"""
    display_header()
    
    # Initialize default preprocessor
    preprocessor = TextPreprocessor(enable_stemming=True)
    logger.info("Application started with default configuration")
    
    while True:
        display_menu()
        choice = input("\n👉 Enter your choice (1-6): ").strip()
        
        if choice == '1':
            process_single_text(preprocessor)
        elif choice == '2':
            batch_process_csv(preprocessor)
        elif choice == '3':
            compare_text(preprocessor)
        elif choice == '4':
            preprocessor = configure_preprocessor()
        elif choice == '5':
            show_sample_output()
        elif choice == '6':
            print("\n👋 Thank you for using Text Preprocessing Pipeline!")
            print("   Goodbye!\n")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"\n❌ An error occurred: {e}")
        sys.exit(1)
