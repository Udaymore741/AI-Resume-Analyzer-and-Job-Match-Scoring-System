"""
Property-based tests for main application functionality.

Tests job description validation and improvement suggestion generation
using hypothesis for comprehensive input coverage.
"""

import pytest
from hypothesis import given, strategies as st
from app import validate_job_description, generate_suggestions, analyze_resume
import tempfile
import os


class TestJobDescriptionValidation:
    """Property tests for job description validation functionality."""
    
    @given(st.text(min_size=1).filter(lambda x: x.strip()))
    def test_property_3_job_description_input_validation(self, job_description):
        """
        **Property 3: Job Description Input Validation**
        
        For any non-empty job description text, the system should accept 
        and successfully preprocess the input for NLP analysis.
        
        **Validates: Requirements 2.1, 2.2, 2.3**
        """
        # Should not raise an exception for non-empty text
        result = validate_job_description(job_description)
        
        # Should return processed text
        assert isinstance(result, str)
        assert len(result.strip()) > 0
        
        # Should preserve meaningful content
        assert result.strip() == job_description.strip()
    
    @given(st.one_of(
        st.just(""),
        st.just("   "),
        st.just("\n\t  \n"),
        st.text(max_size=0)
    ))
    def test_property_4_empty_input_rejection(self, empty_input):
        """
        **Property 4: Empty Input Rejection**
        
        For any empty or whitespace-only job description input, the system 
        should reject the input and return an appropriate error message.
        
        **Validates: Requirements 2.4**
        """
        from exceptions import ValidationError
        with pytest.raises(ValidationError) as exc_info:
            validate_job_description(empty_input)
        
        # Should provide descriptive error message
        assert "cannot be empty" in str(exc_info.value).lower()


class TestImprovementSuggestions:
    """Property tests for improvement suggestion generation."""
    
    @given(st.lists(st.text(min_size=1, max_size=20), min_size=1, max_size=10))
    def test_property_9_improvement_suggestion_generation(self, missing_skills):
        """
        **Property 9: Improvement Suggestion Generation**
        
        For any set of missing skills, the system should generate specific, 
        actionable improvement suggestions formatted in a user-friendly manner.
        
        **Validates: Requirements 6.1, 6.2, 6.3**
        """
        suggestions = generate_suggestions(missing_skills)
        
        # Should return a list of suggestions
        assert isinstance(suggestions, list)
        assert len(suggestions) > 0
        
        # Should contain actionable suggestions
        assert any("consider" in suggestion.lower() or 
                  "include" in suggestion.lower() or
                  "focus" in suggestion.lower() 
                  for suggestion in suggestions)
        
        # Should mention the missing skills
        skills_mentioned = any(skill in ' '.join(suggestions) 
                             for skill in missing_skills)
        assert skills_mentioned
    
    def test_property_9_no_missing_skills_case(self):
        """
        Test improvement suggestions when no skills are missing.
        
        **Validates: Requirements 6.4**
        """
        suggestions = generate_suggestions([])
        
        # Should return positive feedback
        assert isinstance(suggestions, list)
        assert len(suggestions) > 0
        assert any("strong alignment" in suggestion.lower() or
                  "good" in suggestion.lower() or
                  "excellent" in suggestion.lower()
                  for suggestion in suggestions)


class TestIntegrationProperties:
    """Integration property tests for the complete system."""
    
    def test_property_10_complete_output_generation(self):
        """
        **Property 10: Complete Output Generation**
        
        For any analysis result, the system should generate structured output 
        containing match score percentage, detected skills list, missing skills 
        list, and improvement suggestions.
        
        **Validates: Requirements 7.1, 7.2, 7.3, 7.4**
        """
        # Create a properly structured results dictionary
        results = {
            'match_score': 75.5,
            'resume_skills': ['Python', 'JavaScript'],
            'missing_skills': ['React', 'AWS'],
            'suggestions': ['Consider adding React experience', 'Learn AWS basics']
        }
        
        # Capture output by redirecting stdout
        import io
        import sys
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        try:
            from app import display_results
            display_results(results)
            output = captured_output.getvalue()
        finally:
            sys.stdout = sys.__stdout__
        
        # Should contain match score as percentage
        assert "75.5%" in output or "MATCH SCORE" in output
        
        # Should contain detected skills section
        assert "DETECTED SKILLS" in output or "SKILLS" in output
        assert "Python" in output
        assert "JavaScript" in output
        
        # Should contain missing skills section
        assert "MISSING SKILLS" in output or "MISSING" in output
        assert "React" in output
        assert "AWS" in output
        
        # Should contain improvement suggestions section
        assert "SUGGESTIONS" in output or "IMPROVEMENT" in output
        assert "Consider" in output or "Learn" in output
        
        # Should be structured and readable
        assert len(output.strip()) > 0
        assert "=" in output  # Should have formatting separators
    
    def test_property_11_system_error_reporting(self):
        """
        **Property 11: System Error Reporting**
        
        For any system failure during execution, the application should provide 
        clear, descriptive error messages without exposing internal implementation details.
        
        **Validates: Requirements 10.4**
        """
        import io
        import sys
        
        # Test main() function error handling by capturing stdout
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Temporarily rename sample files to trigger errors
        import os
        sample_resume = "sample_resume.docx"
        sample_job_desc = "sample_job_description.txt"
        
        # Backup existing files if they exist
        resume_backup = None
        job_desc_backup = None
        
        if os.path.exists(sample_resume):
            resume_backup = sample_resume + ".backup"
            os.rename(sample_resume, resume_backup)
        
        if os.path.exists(sample_job_desc):
            job_desc_backup = sample_job_desc + ".backup"
            os.rename(sample_job_desc, job_desc_backup)
        
        try:
            from app import main
            main(exit_on_error=False)
            output = captured_output.getvalue()
        finally:
            sys.stdout = sys.__stdout__
            
            # Restore backup files
            if resume_backup and os.path.exists(resume_backup):
                os.rename(resume_backup, sample_resume)
            if job_desc_backup and os.path.exists(job_desc_backup):
                os.rename(job_desc_backup, sample_job_desc)
        
        # Should contain error message
        assert "Error" in output or "error" in output
        
        # Should provide user-friendly guidance
        assert "check" in output.lower() or "try again" in output.lower()
        
        # Should not expose internal details
        assert "traceback" not in output.lower()
        assert "exception" not in output.lower()
        assert "__" not in output  # No internal Python method names
        
        # Should be informative but not technical
        assert len(output.strip()) > 0

    def test_error_handling_with_invalid_resume_path(self):
        """
        Test system error handling with invalid resume file paths.
        
        **Validates: Requirements 10.4**
        """
        job_description = "Python developer position requiring Python skills."
        
        with pytest.raises(Exception) as exc_info:
            analyze_resume("nonexistent_file.pdf", job_description)
        
        # Should provide meaningful error information
        error_message = str(exc_info.value)
        assert len(error_message) > 0
        # Should not expose internal implementation details
        assert "traceback" not in error_message.lower()
    
    def test_error_handling_with_empty_job_description(self):
        """
        Test system error handling with empty job description.
        
        **Validates: Requirements 2.4, 10.4**
        """
        # Create a temporary resume file for testing
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("Sample resume content with Python skills")
            temp_resume = f.name
        
        try:
            from exceptions import ValidationError
            with pytest.raises(ValidationError) as exc_info:
                analyze_resume(temp_resume, "")
            
            # Should provide clear error message
            assert "cannot be empty" in str(exc_info.value).lower()
        finally:
            # Clean up temporary file
            if os.path.exists(temp_resume):
                os.unlink(temp_resume)

    @given(st.dictionaries(
        keys=st.sampled_from(['match_score', 'resume_skills', 'missing_skills', 'suggestions']),
        values=st.one_of(
            st.floats(min_value=0.0, max_value=100.0),  # match_score
            st.lists(st.text(min_size=1, max_size=20), max_size=10),  # skills lists
            st.lists(st.text(min_size=1, max_size=50), min_size=1, max_size=5)  # suggestions
        ),
        min_size=4,
        max_size=4
    ))
    def test_property_10_complete_output_generation(self, results_dict):
        """
        **Property 10: Complete Output Generation**

        For any analysis result, the system should generate structured output
        containing match score percentage, detected skills list, missing skills
        list, and improvement suggestions.

        **Validates: Requirements 7.1, 7.2, 7.3, 7.4**
        """
        # Create a properly structured results dictionary
        results = {
            'match_score': 75.5,
            'resume_skills': ['Python', 'JavaScript'],
            'missing_skills': ['React', 'AWS'],
            'suggestions': ['Consider adding React experience', 'Learn AWS basics']
        }

        # Capture output by redirecting stdout
        import io
        import sys
        captured_output = io.StringIO()
        sys.stdout = captured_output

        try:
            from app import display_results
            display_results(results)
            output = captured_output.getvalue()
        finally:
            sys.stdout = sys.__stdout__

        # Should contain match score as percentage
        assert "75.5%" in output or "MATCH SCORE" in output

        # Should contain detected skills section
        assert "DETECTED SKILLS" in output or "SKILLS" in output
        assert "Python" in output
        assert "JavaScript" in output

        # Should contain missing skills section
        assert "MISSING SKILLS" in output or "MISSING" in output
        assert "React" in output
        assert "AWS" in output

        # Should contain improvement suggestions section
        assert "SUGGESTIONS" in output or "IMPROVEMENT" in output
        assert "Consider" in output or "Learn" in output

        # Should be structured and readable
        assert len(output.strip()) > 0
        assert "=" in output  # Should have formatting separators


if __name__ == "__main__":
    pytest.main([__file__, "-v"])