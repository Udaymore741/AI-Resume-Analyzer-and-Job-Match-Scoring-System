"""
Test module for JobMatcher class.

Tests both unit functionality and property-based correctness properties.
"""

import pytest
from hypothesis import given, strategies as st
from job_matcher import JobMatcher


class TestJobMatcher:
    """Test cases for JobMatcher functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.matcher = JobMatcher()
    
    def test_basic_similarity_calculation(self):
        """Test basic similarity calculation with known examples."""
        resume_text = "Python developer with machine learning experience"
        job_desc = "Looking for Python developer with ML skills"
        
        similarity = self.matcher.calculate_similarity(resume_text, job_desc)
        
        assert 0.0 <= similarity <= 1.0
        assert similarity > 0.1  # Should have some similarity
    
    def test_get_match_score_percentage(self):
        """Test match score conversion to percentage."""
        resume_text = "Java developer with Spring framework experience"
        job_desc = "Java Spring developer position available"
        
        score = self.matcher.get_match_score(resume_text, job_desc)
        
        assert 0.0 <= score <= 100.0
        assert isinstance(score, float)
    
    def test_empty_input_handling(self):
        """Test handling of empty inputs."""
        assert self.matcher.get_match_score("", "some job description") == 0.0
        assert self.matcher.get_match_score("some resume", "") == 0.0
        assert self.matcher.get_match_score("", "") == 0.0
    def test_identical_text_perfect_match(self):
        """Test that identical texts return 100% match."""
        text = "Python developer with machine learning and data science experience"
        
        score = self.matcher.get_match_score(text, text)
        
        assert score == 100.0


# Property-Based Tests

@given(st.text(min_size=5, max_size=1000).filter(lambda x: len(x.split()) >= 2 and not x.isdigit()))
def test_property_similarity_score_calculation(text1):
    """
    **Property 5: Similarity Score Calculation**
    **Validates: Requirements 3.1, 3.2, 3.3, 3.4**
    
    For any two text inputs, the Job_Matcher should calculate TF-IDF vectors 
    and cosine similarity, returning a match score between 0% and 100% with 
    appropriate precision.
    """
    from exceptions import TextAnalysisError
    matcher = JobMatcher()
    text2 = "Python developer with machine learning experience"
    
    try:
        # Test calculate_similarity returns value in [0.0, 1.0]
        similarity = matcher.calculate_similarity(text1, text2)
        assert 0.0 <= similarity <= 1.0
        assert isinstance(similarity, float)
        
        # Test get_match_score returns percentage in [0.0, 100.0]
        score = matcher.get_match_score(text1, text2)
        assert 0.0 <= score <= 100.0
        assert isinstance(score, float)
    except TextAnalysisError as e:
        if "empty vocabulary" in str(e):
            # Skip this test case as it contains only stop words
            return
        else:
            raise


@given(st.text(min_size=5, max_size=1000).filter(lambda x: len(x.split()) >= 2 and not x.isdigit()))
def test_property_identical_text_perfect_match(text):
    """
    **Property 6: Identical Text Perfect Match**
    **Validates: Requirements 3.5**
    
    For any text input, when compared with itself, the Job_Matcher should 
    return exactly 100% match score.
    """
    from exceptions import TextAnalysisError
    matcher = JobMatcher()
    
    # Skip texts that would result in empty vocabulary
    try:
        score = matcher.get_match_score(text, text)
        assert score == 100.0
    except TextAnalysisError as e:
        if "empty vocabulary" in str(e):
            # Skip this test case as it contains only stop words
            return
        else:
            raise