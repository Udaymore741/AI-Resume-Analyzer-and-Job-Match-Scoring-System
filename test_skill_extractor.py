"""
Test module for SkillExtractor functionality.

Tests both specific examples and property-based validation
of skill detection and missing skills analysis.
"""

import pytest
from hypothesis import given, strategies as st
from skill_extractor import SkillExtractor


class TestSkillExtractor:
    """Test cases for SkillExtractor class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.extractor = SkillExtractor()
    
    def test_extract_skills_basic(self):
        """Test basic skill extraction with known examples."""
        text = "I have experience with Python, JavaScript, React, and AWS."
        skills = self.extractor.extract_skills(text)
        
        expected = ['AWS', 'JavaScript', 'Python', 'React']
        assert skills == expected
    
    def test_extract_skills_case_insensitive(self):
        """Test case-insensitive skill detection."""
        text = "PYTHON and javascript and REACT"
        skills = self.extractor.extract_skills(text)
        
        assert 'Python' in skills
        assert 'JavaScript' in skills
        assert 'React' in skills
    
    def test_extract_skills_empty_input(self):
        """Test handling of empty input."""
        assert self.extractor.extract_skills("") == []
        assert self.extractor.extract_skills("   ") == []
        assert self.extractor.extract_skills(None) == []
    
    def test_extract_skills_no_duplicates(self):
        """Test that duplicate skills are removed."""
        text = "Python Python PYTHON python JavaScript js"
        skills = self.extractor.extract_skills(text)
        
        # Should only contain each skill once
        assert skills.count('Python') == 1
        assert skills.count('JavaScript') == 1
    
    def test_extract_skills_all_supported(self):
        """Test detection of all supported skills."""
        text = """
        I have experience with Python, Java, JavaScript, React, Node.js,
        SQL, MongoDB, AWS, Docker, REST APIs, and Machine Learning.
        """
        skills = self.extractor.extract_skills(text)
        
        expected_skills = [
            'AWS', 'Docker', 'Java', 'JavaScript', 'Machine Learning',
            'MongoDB', 'Node.js', 'Python', 'REST APIs', 'React', 'SQL'
        ]
        assert skills == expected_skills
    
    def test_find_missing_skills_basic(self):
        """Test basic missing skills detection."""
        resume_skills = ['Python', 'JavaScript']
        job_description = "Looking for Python, JavaScript, React, and AWS experience."
        
        missing = self.extractor.find_missing_skills(resume_skills, job_description)
        expected = ['AWS', 'React']
        assert missing == expected
    
    def test_find_missing_skills_no_missing(self):
        """Test when no skills are missing."""
        resume_skills = ['Python', 'JavaScript', 'React']
        job_description = "Looking for Python and JavaScript experience."
        
        missing = self.extractor.find_missing_skills(resume_skills, job_description)
        assert missing == []
    
    def test_find_missing_skills_empty_job_description(self):
        """Test handling of empty job description."""
        resume_skills = ['Python', 'JavaScript']
        
        assert self.extractor.find_missing_skills(resume_skills, "") == []
        assert self.extractor.find_missing_skills(resume_skills, "   ") == []
        assert self.extractor.find_missing_skills(resume_skills, None) == []


# Property-based tests
class TestSkillExtractorProperties:
    """Property-based tests for SkillExtractor."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.extractor = SkillExtractor()
        self.all_skills = list(self.extractor.skill_patterns.keys())
    
    @given(st.text())
    def test_extract_skills_returns_list(self, text):
        """
        **Property 7: Comprehensive Skill Detection**
        **Validates: Requirements 4.1-4.12**
        
        For any text input, extract_skills should return a list.
        """
        result = self.extractor.extract_skills(text)
        assert isinstance(result, list)
    
    @given(st.text())
    def test_extract_skills_no_duplicates_property(self, text):
        """
        **Property 7: Comprehensive Skill Detection**
        **Validates: Requirements 4.12**
        
        For any text input, extract_skills should return deduplicated results.
        """
        skills = self.extractor.extract_skills(text)
        assert len(skills) == len(set(skills))
    
    @given(st.text())
    def test_extract_skills_sorted_output(self, text):
        """
        **Property 7: Comprehensive Skill Detection**
        **Validates: Requirements 4.12**
        
        For any text input, extract_skills should return sorted results.
        """
        skills = self.extractor.extract_skills(text)
        assert skills == sorted(skills)
    
    @given(st.text())
    def test_extract_skills_only_known_skills(self, text):
        """
        **Property 7: Comprehensive Skill Detection**
        **Validates: Requirements 4.1-4.11**
        
        For any text input, extract_skills should only return predefined skills.
        """
        skills = self.extractor.extract_skills(text)
        for skill in skills:
            assert skill in self.all_skills
    
    @given(st.lists(st.sampled_from([
        'Python', 'Java', 'JavaScript', 'React', 'Node.js', 'SQL', 
        'MongoDB', 'AWS', 'Docker', 'REST APIs', 'Machine Learning'
    ])), st.text())
    def test_find_missing_skills_property(self, resume_skills, job_description):
        """
        **Property 8: Missing Skills Analysis**
        **Validates: Requirements 5.1, 5.2, 5.3**
        
        For any combination of resume skills and job description,
        missing skills should be skills in job description but not in resume.
        """
        missing = self.extractor.find_missing_skills(resume_skills, job_description)
        
        # Missing skills should be a list
        assert isinstance(missing, list)
        
        # Missing skills should be sorted
        assert missing == sorted(missing)
        
        # Missing skills should not contain duplicates
        assert len(missing) == len(set(missing))
        
        # All missing skills should be valid skills
        for skill in missing:
            assert skill in self.all_skills
        
        # Missing skills should not be in resume skills (case insensitive)
        resume_skills_lower = [skill.lower() for skill in resume_skills]
        for skill in missing:
            assert skill.lower() not in resume_skills_lower
    
    def test_skill_detection_with_known_patterns(self):
        """
        **Property 7: Comprehensive Skill Detection**
        **Validates: Requirements 4.1-4.11**
        
        Test that all predefined skill patterns are correctly detected.
        """
        # Test each skill with its primary pattern
        test_cases = {
            'Python': 'I program in Python',
            'Java': 'I use Java for development',
            'JavaScript': 'I know JavaScript well',
            'React': 'I build apps with React',
            'Node.js': 'I use Node.js for backend',
            'SQL': 'I write SQL queries',
            'MongoDB': 'I use MongoDB database',
            'AWS': 'I deploy on AWS',
            'Docker': 'I use Docker containers',
            'REST APIs': 'I build REST APIs',
            'Machine Learning': 'I work with Machine Learning'
        }
        
        for expected_skill, text in test_cases.items():
            skills = self.extractor.extract_skills(text)
            assert expected_skill in skills, f"Failed to detect {expected_skill} in '{text}'"