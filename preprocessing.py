"""
Text Preprocessing Pipeline Module
===================================
A modular and reusable text preprocessing pipeline for NLP tasks.
Implements custom tokenization, stopword removal, lemmatization, and stemming.
"""

import re
import string
import logging
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer, PorterStemmer
from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Ensure NLTK data is downloaded
import nltk
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)


class TextPreprocessor:
    """
    A reusable text preprocessing class that handles:
    - Text cleaning (lowercase, punctuation, special characters, numbers)
    - Custom tokenization using regex
    - Stopword removal
    - Lemmatization
    - Stemming (optional, for comparison)
    """

    def __init__(self, remove_numbers=True, custom_stopwords=None, enable_stemming=False):
        """
        Initialize the preprocessor with configurable options.

        Args:
            remove_numbers (bool): Whether to remove numbers from text
            custom_stopwords (list): Additional custom stopwords to remove
            enable_stemming (bool): Whether to apply stemming (for comparison with lemmatization)
        """
        self.remove_numbers = remove_numbers
        self.enable_stemming = enable_stemming

        # Load default stopwords and merge with custom ones
        self.stop_words = set(stopwords.words('english'))
        if custom_stopwords:
            self.stop_words.update(custom_stopwords)

        # Initialize lemmatizer and stemmer
        self.lemmatizer = WordNetLemmatizer()
        self.stemmer = PorterStemmer() if enable_stemming else None

        logger.info("TextPreprocessor initialized successfully")

    def clean_text(self, text):
        """
        Clean raw text by converting to lowercase, removing punctuation,
        special characters, numbers (optional), and extra spaces.

        Args:
            text (str): Raw input text

        Returns:
            str: Cleaned text
        """
        if not text or not isinstance(text, str):
            logger.warning("Empty or invalid input received")
            return ""

        # Convert to lowercase
        text = text.lower()
        logger.debug(f"After lowercase conversion: {text}")

        # Remove special characters and punctuation
        # Keep only alphanumeric and spaces
        text = re.sub(r'[^\w\s]', '', text)
        logger.debug(f"After removing punctuation: {text}")

        # Remove numbers if enabled
        if self.remove_numbers:
            text = re.sub(r'\d+', '', text)
            logger.debug(f"After removing numbers: {text}")

        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        logger.debug(f"After removing extra spaces: {text}")

        return text

    def tokenize(self, text):
        """
        Custom tokenization using regex.
        Splits text into individual words/tokens.

        Args:
            text (str): Cleaned text

        Returns:
            list: List of tokens
        """
        # Custom tokenizer using regex - extracts word boundaries
        tokens = re.findall(r'\b[a-z]+\b', text)
        logger.debug(f"Tokens after custom tokenization: {tokens}")
        return tokens

    def remove_stopwords(self, tokens):
        """
        Remove stopwords from the token list.

        Args:
            tokens (list): List of tokens

        Returns:
            list: Tokens with stopwords removed
        """
        filtered_tokens = [token for token in tokens if token not in self.stop_words]
        logger.debug(f"After stopword removal: {filtered_tokens}")
        return filtered_tokens

    def _get_wordnet_pos(self, treebank_tag):
        """
        Convert POS tag from NLTK to WordNet format.

        Args:
            treebank_tag (str): POS tag from NLTK

        Returns:
            str: WordNet POS tag (default: noun)
        """
        if treebank_tag.startswith('J'):
            return 'a'  # Adjective
        elif treebank_tag.startswith('V'):
            return 'v'  # Verb
        elif treebank_tag.startswith('N'):
            return 'n'  # Noun
        elif treebank_tag.startswith('R'):
            return 'r'  # Adverb
        else:
            return 'n'  # Default to noun

    def lemmatize(self, tokens):
        """
        Apply lemmatization to convert words to their base form using POS tagging.

        Args:
            tokens (list): List of tokens

        Returns:
            list: Lemmatized tokens
        """
        # Get POS tags for tokens
        pos_tags = pos_tag(tokens)
        
        # Lemmatize with POS tags for better accuracy
        lemmatized_tokens = [
            self.lemmatizer.lemmatize(token, pos=self._get_wordnet_pos(tag))
            for token, tag in pos_tags
        ]
        logger.debug(f"After lemmatization: {lemmatized_tokens}")
        return lemmatized_tokens

    def stem(self, tokens):
        """
        Apply stemming (optional, for comparison with lemmatization).

        Args:
            tokens (list): List of tokens

        Returns:
            list: Stemmed tokens
        """
        if not self.stemmer:
            return tokens
        stemmed_tokens = [self.stemmer.stem(token) for token in tokens]
        logger.debug(f"After stemming: {stemmed_tokens}")
        return stemmed_tokens

    def preprocess(self, text, return_steps=False):
        """
        Main pipeline function that combines all preprocessing steps.

        Args:
            text (str): Raw input text
            return_steps (bool): If True, returns intermediate steps for logging/display

        Returns:
            list or tuple: Processed tokens (and intermediate steps if return_steps=True)
        """
        steps = {}

        # Step 1: Clean text
        cleaned_text = self.clean_text(text)
        steps['cleaned_text'] = cleaned_text

        # Step 2: Tokenize
        tokens = self.tokenize(cleaned_text)
        steps['tokenized'] = tokens

        # Step 3: Remove stopwords
        filtered_tokens = self.remove_stopwords(tokens)
        steps['stopwords_removed'] = filtered_tokens

        # Step 4: Lemmatize
        lemmatized_tokens = self.lemmatize(filtered_tokens)
        steps['lemmatized'] = lemmatized_tokens

        # Step 5: Stem (if enabled)
        if self.enable_stemming:
            stemmed_tokens = self.stem(filtered_tokens)
            steps['stemmed'] = stemmed_tokens

        if return_steps:
            return lemmatized_tokens, steps

        return lemmatized_tokens

    def preprocess_batch(self, texts):
        """
        Process a batch of texts.

        Args:
            texts (list): List of text strings

        Returns:
            list: List of processed token lists
        """
        results = []
        for i, text in enumerate(texts):
            logger.info(f"Processing text {i+1}/{len(texts)}")
            processed = self.preprocess(text)
            results.append(processed)
        return results

    def compare_raw_vs_processed(self, text):
        """
        Compare raw text vs fully processed text.

        Args:
            text (str): Raw input text

        Returns:
            dict: Dictionary with raw and processed text comparison
        """
        processed_tokens = self.preprocess(text)
        return {
            'raw_text': text,
            'processed_tokens': processed_tokens,
            'processed_text': ' '.join(processed_tokens),
            'original_word_count': len(text.split()),
            'processed_word_count': len(processed_tokens)
        }


def preprocess(text, remove_numbers=True, custom_stopwords=None):
    """
    Convenience function for quick preprocessing.

    Args:
        text (str): Raw input text
        remove_numbers (bool): Whether to remove numbers
        custom_stopwords (list): Additional custom stopwords

    Returns:
        list: Processed tokens
    """
    preprocessor = TextPreprocessor(
        remove_numbers=remove_numbers,
        custom_stopwords=custom_stopwords
    )
    return preprocessor.preprocess(text)


if __name__ == "__main__":
    # Example usage
    sample_text = "I am loving the new AI tools! They are running amazingly well."
    
    print("=" * 60)
    print("Text Preprocessing Pipeline - Demo")
    print("=" * 60)
    
    # Initialize preprocessor
    preprocessor = TextPreprocessor(enable_stemming=True)
    
    # Process with steps
    result, steps = preprocessor.preprocess(sample_text, return_steps=True)
    
    print(f"\nInput: {sample_text}")
    print(f"\nCleaned: {steps['cleaned_text']}")
    print(f"Tokenized: {steps['tokenized']}")
    print(f"After stopword removal: {steps['stopwords_removed']}")
    print(f"Lemmatized: {steps['lemmatized']}")
    print(f"Stemmed: {steps['stemmed']}")
    print(f"\nFinal Output: {result}")
    
    # Comparison
    print("\n" + "=" * 60)
    comparison = preprocessor.compare_raw_vs_processed(sample_text)
    print(f"Raw: {comparison['raw_text']}")
    print(f"Processed: {comparison['processed_text']}")
    print(f"Original words: {comparison['original_word_count']} -> Processed words: {comparison['processed_word_count']}")
