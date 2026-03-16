"""
Job Matcher Module

Implements NLP-based similarity analysis between resumes and job descriptions.
Uses TF-IDF vectorization and cosine similarity for match scoring.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
import string
import logging
from typing import List
from exceptions import TextAnalysisError

# Configure logging
logger = logging.getLogger(__name__)


class JobMatcher:
    """
    Calculates similarity scores between resume text and job descriptions.
    
    Uses TF-IDF (Term Frequency-Inverse Document Frequency) vectorization
    and cosine similarity to generate match scores.
    """
    
    def __init__(self):
        """Initialize the JobMatcher with TF-IDF vectorizer."""
        self.vectorizer = TfidfVectorizer(
            stop_words='english',
            lowercase=True,
            max_features=5000,
            ngram_range=(1, 2)  # Include both unigrams and bigrams
        )
    
    def _preprocess_text(self, text: str) -> str:
        """
        Preprocess text for NLP analysis.
        
        Args:
            text: Raw text to preprocess
            
        Returns:
            Cleaned and normalized text
        """
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text.strip())
        
        # Remove special characters but keep alphanumeric and spaces
        text = re.sub(r'[^\w\s]', ' ', text)
        
        return text
    
    def calculate_similarity(self, resume_text: str, job_description: str) -> float:
        """
        Calculate raw cosine similarity between resume and job description.
        
        Args:
            resume_text: Text content from resume
            job_description: Job description text
            
        Returns:
            Similarity score between 0.0 and 1.0
            
        Raises:
            TextAnalysisError: If similarity calculation fails
        """
        try:
            logger.debug("Starting similarity calculation")
            
            if not resume_text or not job_description:
                logger.warning("Empty text provided for similarity calculation")
                return 0.0
            
            # Preprocess texts
            resume_clean = self._preprocess_text(resume_text)
            job_clean = self._preprocess_text(job_description)
            
            logger.debug(f"Resume text length after preprocessing: {len(resume_clean)}")
            logger.debug(f"Job description length after preprocessing: {len(job_clean)}")
            
            # Handle edge case where texts are identical
            if resume_clean == job_clean and resume_clean.strip():
                logger.info("Identical texts detected, returning perfect match")
                return 1.0
            
            # Create TF-IDF vectors
            documents = [resume_clean, job_clean]
            try:
                tfidf_matrix = self.vectorizer.fit_transform(documents)
            except ValueError as e:
                if "empty vocabulary" in str(e):
                    # Handle case where documents only contain stop words
                    logger.warning("Documents contain only stop words or numbers, checking for exact match")
                    if resume_clean.strip() == job_clean.strip():
                        return 1.0
                    else:
                        return 0.0
                else:
                    raise
            
            logger.debug(f"TF-IDF matrix shape: {tfidf_matrix.shape}")
            
            # Calculate cosine similarity
            similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
            similarity_score = float(similarity_matrix[0][0])
            
            logger.info(f"Calculated similarity score: {similarity_score:.4f}")
            return similarity_score
            
        except Exception as e:
            logger.error(f"Error calculating similarity: {str(e)}")
            raise TextAnalysisError(f"Failed to calculate text similarity: {str(e)}")
    
    def get_match_score(self, resume_text: str, job_description: str) -> float:
        """
        Get match score as percentage between resume and job description.
        
        Args:
            resume_text: Text content from resume
            job_description: Job description text
            
        Returns:
            Match score as percentage (0.0 to 100.0)
            
        Raises:
            TextAnalysisError: If match score calculation fails
        """
        try:
            if not resume_text.strip() or not job_description.strip():
                logger.warning("Empty text provided for match score calculation")
                return 0.0
            
            similarity = self.calculate_similarity(resume_text, job_description)
            
            # Convert to percentage and round to 1 decimal place
            match_score = round(similarity * 100, 1)
            logger.info(f"Final match score: {match_score}%")
            
            return match_score
            
        except Exception as e:
            if isinstance(e, TextAnalysisError):
                raise
            logger.error(f"Unexpected error calculating match score: {str(e)}")
            raise TextAnalysisError(f"Failed to calculate match score: {str(e)}")