# Text Preprocessing Pipeline with Custom Tokenization & Lemmatization

A modular and reusable text preprocessing pipeline for NLP tasks, implementing custom tokenization, stopword removal, lemmatization, and stemming.

## 🎯 Features

- ✅ **Text Cleaning**: Lowercase conversion, punctuation removal, special character handling
- ✅ **Custom Tokenization**: Regex-based tokenization (not just default library)
- ✅ **Stopword Removal**: NLTK stopwords with custom stopword support
- ✅ **Lemmatization**: WordNet lemmatizer for base form conversion
- ✅ **Stemming**: Porter Stemmer for comparison with lemmatization
- ✅ **CLI Menu System**: Interactive interface for single and batch processing
- ✅ **Batch Processing**: Process full CSV datasets
- ✅ **Logging System**: Detailed step-by-step output tracking
- ✅ **Comparison Mode**: Raw vs processed text comparison
- ✅ **Edge Case Handling**: Empty input, special characters, mixed text

## 📁 Project Structure

```
Text_Preprocessing_Pipeline/
│── main.py                  # CLI application with menu system
│── preprocessing.py         # Core preprocessing module (class & functions)
│── sample.csv               # Sample dataset for batch processing
│── sample_processed.csv     # Output after batch processing (generated)
│── README.md                # This file
```

## 🛠 Installation

### Prerequisites
- Python 3.7+
- pip

### Setup

```bash
# Install required packages
pip install nltk

# NLTK data will be downloaded automatically on first run
```

## 🚀 Usage

### Method 1: Interactive CLI Mode

```bash
python main.py
```

You will see a menu with options:
1. **Process Single Text** - Enter a sentence and see step-by-step processing
2. **Batch Process CSV File** - Process a CSV file with text data
3. **Compare Raw vs Processed** - View detailed comparison
4. **Configure Preprocessor** - Customize settings
5. **View Sample Output** - See example preprocessing results
6. **Exit**

### Method 2: Import as Module

```python
from preprocessing import TextPreprocessor, preprocess

# Quick preprocessing
result = preprocess("I am loving the new AI tools!")
print(result)  # ['love', 'new', 'ai', 'tool']

# Advanced usage with class
preprocessor = TextPreprocessor(
    remove_numbers=True,
    custom_stopwords=['custom', 'words'],
    enable_stemming=True
)

# Process with detailed steps
tokens, steps = preprocessor.preprocess("Your text here", return_steps=True)
print(f"Cleaned: {steps['cleaned_text']}")
print(f"Tokens: {steps['tokenized']}")
print(f"Lemmatized: {steps['lemmatized']}")
```

### Method 3: Direct Module Execution

```bash
python preprocessing.py
```

This will run the demo example showing the preprocessing steps.

## 📊 Example

### Input:
```
"I am loving the new AI tools! They are running amazingly well."
```

### Output:
```
['love', 'new', 'ai', 'tool', 'run', 'amazingly', 'well']
```

### Processing Steps:
1. **Clean**: "i am loving the new ai tools they are running amazingly well"
2. **Tokenize**: ['i', 'am', 'loving', 'the', 'new', 'ai', 'tools', 'they', 'are', 'running', 'amazingly', 'well']
3. **Stopword Removal**: ['loving', 'new', 'ai', 'tools', 'running', 'amazingly', 'well']
4. **Lemmatization**: ['love', 'new', 'ai', 'tool', 'run', 'amazingly', 'well']

## 🔧 Configuration Options

When initializing `TextPreprocessor`, you can configure:

- `remove_numbers` (bool): Remove numeric digits from text
- `custom_stopwords` (list): Add your own stopwords
- `enable_stemming` (bool): Enable Porter stemming for comparison

## 📋 Batch Processing

1. Prepare a CSV file with a text column
2. Select option 2 from the menu
3. Provide the CSV file path
4. Select which column to process
5. Results are saved to `*_processed.csv`

### Sample CSV Format:
```csv
text
"This is a sample sentence."
"Another example for processing."
```

## 🧪 Testing

Run the module directly to see sample output:

```bash
python preprocessing.py
```

Or use the interactive menu:

```bash
python main.py
```

## 📝 Technical Details

### Custom Tokenization
Uses regex pattern `\b[a-z]+\b` to extract word tokens after cleaning.

### Lemmatization
Converts words to dictionary base form:
- loving → love
- running → running
- tools → tool
- better → better

### Stemming (Optional)
Porter Stemmer algorithm for aggressive word reduction:
- running → run
- beautifully → beauti
- amazing → amaz

## 🎓 Educational Value

This project demonstrates:
- Modular code design
- Class-based architecture
- Regex-based custom tokenization
- NLP preprocessing techniques
- Error handling and logging
- CLI application development
- CSV file processing

## 📄 License

This project is created for educational purposes as part of the AI Developer Internship Program.

## 👨‍💻 Author

Developed as part of the **AI Developer Internship Program** at **Hasnain Karimain Educational Academy**.

---

**Task 2: Create a Text Preprocessing Pipeline with Custom Tokenization & Lemmatization** ✅
