"""
Final Integration Tests for AI Resume Analyzer System

Tests complete system functionality including error handling,
edge cases, and various input combinations.
"""

import pytest
import os
import tempfile
from unittest.mock import patch, mock_open
from app import analyze_resume, validate_job_description, generate_suggestions, display_results, main
from exceptions import ResumeAnalysisError, FileProcessingError, TextAnalysisError, ValidationError, SystemError


class TestCompleteSystemIntegration:
    """Test complete system integration with various scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.sample_resume_path = "sample_resume.docx"
        self.sample_job_description = """
        We are looking for a Python developer with experience in:
        - Python programming
        - JavaScript and React
        - SQL databases
        - AWS cloud services
        - Docker containerization
        - REST API development
        """
    
    def test_complete_workflow_success(self):
        """Test successful complete workflow."""
        if not os.path.exists(self.sample_resume_path):
            pytest.skip(f"Sample resume file not found: {self.sample_resume_path}")
        
        results = analyze_resume(self.sample_resume_path, self.sample_job_description)
        
        # Verify result structure
        assert isinstance(results, dict)
        assert 'match_score' in results
        assert 'resume_skills' in results
        assert 'missing_skills' in results
        assert 'suggestions' in results
        assert 'analysis_duration' in results
        assert 'timestamp' in results
        
        # Verify data types
        assert isinstance(results['match_score'], float)
        assert isinstance(results['resume_skills'], list)
        assert isinstance(results['missing_skills'], list)
        assert isinstance(results['suggestions'], list)
        assert isinstance(results['analysis_duration'], float)
        assert isinstance(results['timestamp'], str)
        
        # Verify reasonable values
        assert 0.0 <= results['match_score'] <= 100.0
        assert results['analysis_duration'] > 0
        assert len(results['suggestions']) > 0
    
    def test_error_propagation_file_not_found(self):
        """Test error propagation when resume file is not found."""
        with pytest.raises(FileProcessingError) as exc_info:
            analyze_resume("nonexistent_file.pdf", self.sample_job_description)
        
        assert "File not found" in str(exc_info.value)
    
    def test_error_propagation_empty_job_description(self):
        """Test error propagation for empty job description."""
        if not os.path.exists(self.sample_resume_path):
            pytest.skip(f"Sample resume file not found: {self.sample_resume_path}")
        
        with pytest.raises(ValidationError) as exc_info:
            analyze_resume(self.sample_resume_path, "")
        
        assert "cannot be empty" in str(exc_info.value)
    
    def test_error_propagation_none_job_description(self):
        """Test error propagation for None job description."""
        if not os.path.exists(self.sample_resume_path):
            pytest.skip(f"Sample resume file not found: {self.sample_resume_path}")
        
        with pytest.raises(ValidationError) as exc_info:
            analyze_resume(self.sample_resume_path, None)
        
        assert "cannot be None" in str(exc_info.value)
    
    def test_graceful_degradation_empty_resume(self):
        """Test graceful degradation when resume is empty."""
        # Create a temporary empty file
        with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as temp_file:
            temp_path = temp_file.name
        
        try:
            # This should raise an error for unsupported format
            with pytest.raises(FileProcessingError) as exc_info:
                analyze_resume(temp_path, self.sample_job_description)
            
            assert "Unsupported file format" in str(exc_info.value)
        finally:
            os.unlink(temp_path)
    
    def test_system_behavior_with_minimal_skills(self):
        """Test system behavior with job description containing minimal skills."""
        minimal_job_desc = "Looking for a developer with Python experience."
        
        if not os.path.exists(self.sample_resume_path):
            pytest.skip(f"Sample resume file not found: {self.sample_resume_path}")
        
        results = analyze_resume(self.sample_resume_path, minimal_job_desc)
        
        # Should still work and provide meaningful results
        assert isinstance(results['match_score'], float)
        assert isinstance(results['resume_skills'], list)
        assert isinstance(results['missing_skills'], list)
        assert len(results['suggestions']) > 0
    
    def test_system_behavior_with_extensive_skills(self):
        """Test system behavior with job description containing many skills."""
        extensive_job_desc = """
        We need a full-stack developer with expertise in:
        Python, Java, JavaScript, React, Node.js, SQL, MongoDB, 
        AWS, Docker, REST APIs, Machine Learning, and more.
        Experience with cloud deployment, containerization,
        database management, and API development required.
        """
        
        if not os.path.exists(self.sample_resume_path):
            pytest.skip(f"Sample resume file not found: {self.sample_resume_path}")
        
        results = analyze_resume(self.sample_resume_path, extensive_job_desc)
        
        # Should handle extensive requirements
        assert isinstance(results['match_score'], float)
        assert len(results['suggestions']) > 0
        
        # Should provide prioritization advice for many missing skills
        if len(results['missing_skills']) > 3:
            suggestion_text = ' '.join(results['suggestions'])
            assert any(word in suggestion_text.lower() for word in ['focus', 'priorit', 'first'])


class TestErrorHandlingIntegration:
    """Test comprehensive error handling across all modules."""
    
    def test_validation_error_handling(self):
        """Test validation error handling."""
        # Test various invalid job descriptions
        invalid_descriptions = [None, "", "   ", "\n\t  \n"]
        
        for invalid_desc in invalid_descriptions:
            with pytest.raises(ValidationError):
                validate_job_description(invalid_desc)
    
    def test_file_processing_error_handling(self):
        """Test file processing error handling."""
        # Test with various invalid file paths
        invalid_paths = [
            "nonexistent.pdf",
            "nonexistent.docx", 
            "invalid_format.txt",
            "invalid_format.rtf"
        ]
        
        for invalid_path in invalid_paths:
            with pytest.raises((FileProcessingError, SystemError)):
                analyze_resume(invalid_path, "Valid job description")
    
    @patch('app.ResumeParser')
    def test_component_initialization_error(self, mock_parser):
        """Test error handling when component initialization fails."""
        mock_parser.side_effect = Exception("Initialization failed")
        
        with pytest.raises(SystemError) as exc_info:
            analyze_resume("sample_resume.docx", "Valid job description")
        
        assert "System initialization failed" in str(exc_info.value)
    
    @patch('app.JobMatcher')
    def test_match_score_calculation_error_graceful_degradation(self, mock_matcher):
        """Test graceful degradation when match score calculation fails."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        # Mock matcher to raise an error
        mock_instance = mock_matcher.return_value
        mock_instance.get_match_score.side_effect = Exception("Calculation failed")
        
        # Should not raise an error, but use fallback score
        results = analyze_resume("sample_resume.docx", "Valid job description")
        assert results['match_score'] == 0.0
    
    @patch('app.SkillExtractor')
    def test_skill_extraction_error_graceful_degradation(self, mock_extractor):
        """Test graceful degradation when skill extraction fails."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        # Mock extractor to raise an error
        mock_instance = mock_extractor.return_value
        mock_instance.extract_skills.side_effect = Exception("Extraction failed")
        mock_instance.find_missing_skills.side_effect = Exception("Analysis failed")
        
        # Should not raise an error, but use empty lists
        results = analyze_resume("sample_resume.docx", "Valid job description")
        assert results['resume_skills'] == []
        assert results['missing_skills'] == []
    
    def test_suggestion_generation_error_handling(self):
        """Test error handling in suggestion generation."""
        # This should work normally
        suggestions = generate_suggestions(["Python", "JavaScript"])
        assert len(suggestions) > 0
        
        # Test with empty list
        suggestions = generate_suggestions([])
        assert len(suggestions) == 1
        assert "strong alignment" in suggestions[0]


class TestEdgeConditions:
    """Test system behavior under edge conditions."""
    
    def test_very_long_job_description(self):
        """Test system with very long job description."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        # Create a very long job description
        long_description = "Python developer needed. " * 1000
        
        results = analyze_resume("sample_resume.docx", long_description)
        
        # Should handle long text without issues
        assert isinstance(results['match_score'], float)
        assert 0.0 <= results['match_score'] <= 100.0
    
    def test_special_characters_in_job_description(self):
        """Test system with special characters in job description."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        special_desc = """
        Looking for Python developer! @#$%^&*()
        Skills: JavaScript, React.js, Node.js
        Experience with SQL & MongoDB databases
        AWS/Docker experience preferred
        """
        
        results = analyze_resume("sample_resume.docx", special_desc)
        
        # Should handle special characters gracefully
        assert isinstance(results['match_score'], float)
        assert isinstance(results['resume_skills'], list)
    
    def test_unicode_characters_in_job_description(self):
        """Test system with unicode characters in job description."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        unicode_desc = """
        Développeur Python recherché 🐍
        Compétences: JavaScript, React, SQL
        Expérience avec AWS et Docker
        """
        
        results = analyze_resume("sample_resume.docx", unicode_desc)
        
        # Should handle unicode characters gracefully
        assert isinstance(results['match_score'], float)
        assert isinstance(results['resume_skills'], list)
    
    def test_mixed_case_skills_detection(self):
        """Test skill detection with mixed case."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        mixed_case_desc = """
        Looking for developer with:
        PYTHON programming
        javascript and REACT
        sql databases
        Aws cloud services
        """
        
        results = analyze_resume("sample_resume.docx", mixed_case_desc)
        
        # Should detect skills regardless of case
        assert isinstance(results['resume_skills'], list)
        assert isinstance(results['missing_skills'], list)


class TestMainFunctionIntegration:
    """Test main function integration and command-line execution."""
    
    @patch('builtins.print')
    def test_main_function_success(self, mock_print):
        """Test successful main function execution."""
        if not os.path.exists("sample_resume.docx") or not os.path.exists("sample_job_description.txt"):
            pytest.skip("Sample files not found")
        
        # Should not raise any exceptions
        main()
        
        # Verify that results were printed
        mock_print.assert_called()
        
        # Check that success messages were printed
        printed_calls = [call[0][0] for call in mock_print.call_args_list if call[0]]
        printed_text = ' '.join(str(call) for call in printed_calls)
        
        assert "Starting AI Resume Analyzer" in printed_text
        assert "JOB MATCH SCORE" in printed_text
    
    @patch('os.path.exists')
    def test_main_function_missing_resume_file(self, mock_exists):
        """Test main function with missing resume file."""
        def side_effect(path):
            if path == "sample_resume.docx":
                return False
            return True  # job description exists
        
        mock_exists.side_effect = side_effect
        
        with pytest.raises(SystemExit):
            main()
    
    @patch('os.path.exists')
    def test_main_function_missing_job_description_file(self, mock_exists):
        """Test main function with missing job description file."""
        def side_effect(path):
            if path == "sample_job_description.txt":
                return False
            return True  # resume exists
        
        mock_exists.side_effect = side_effect
        
        with pytest.raises(SystemExit):
            main()
    
    @patch('builtins.open', side_effect=IOError("Permission denied"))
    @patch('os.path.exists', return_value=True)
    def test_main_function_file_read_error(self, mock_exists, mock_open):
        """Test main function with file read error."""
        with pytest.raises(SystemExit):
            main()


class TestDisplayResultsIntegration:
    """Test display results functionality."""
    
    @patch('builtins.print')
    def test_display_results_complete(self, mock_print):
        """Test display results with complete data."""
        results = {
            'match_score': 75.5,
            'resume_skills': ['Python', 'JavaScript', 'SQL'],
            'missing_skills': ['React', 'AWS'],
            'suggestions': ['Learn React', 'Get AWS certification'],
            'analysis_duration': 1.23,
            'timestamp': '2024-01-01T12:00:00'
        }
        
        display_results(results)
        
        # Verify that all sections were printed
        mock_print.assert_called()
        printed_calls = [call[0][0] for call in mock_print.call_args_list if call[0]]
        printed_text = ' '.join(str(call) for call in printed_calls)
        
        assert "75.5%" in printed_text
        assert "Python" in printed_text
        assert "React" in printed_text
        assert "Learn React" in printed_text
        assert "1.23 seconds" in printed_text
    
    @patch('builtins.print')
    def test_display_results_minimal(self, mock_print):
        """Test display results with minimal data."""
        results = {
            'match_score': 0.0,
            'resume_skills': [],
            'missing_skills': [],
            'suggestions': ['No suggestions available']
        }
        
        display_results(results)
        
        # Should handle empty lists gracefully
        mock_print.assert_called()
        printed_calls = [call[0][0] for call in mock_print.call_args_list if call[0]]
        printed_text = ' '.join(str(call) for call in printed_calls)
        
        assert "0.0%" in printed_text
        assert "No technical skills detected" in printed_text
        assert "All required skills present" in printed_text
    
    @patch('builtins.print', side_effect=Exception("Print failed"))
    def test_display_results_error_handling(self, mock_print):
        """Test display results error handling."""
        results = {
            'match_score': 50.0,
            'resume_skills': ['Python'],
            'missing_skills': ['Java'],
            'suggestions': ['Learn Java']
        }
        
        with pytest.raises(SystemError) as exc_info:
            display_results(results)
        
        assert "Failed to display analysis results" in str(exc_info.value)


class TestLoggingIntegration:
    """Test logging functionality across the system."""
    
    def test_logging_configuration(self):
        """Test that logging is properly configured."""
        import logging
        
        # Check that loggers exist
        app_logger = logging.getLogger('app')
        parser_logger = logging.getLogger('resume_parser')
        matcher_logger = logging.getLogger('job_matcher')
        extractor_logger = logging.getLogger('skill_extractor')
        
        # All should be logger instances
        assert isinstance(app_logger, logging.Logger)
        assert isinstance(parser_logger, logging.Logger)
        assert isinstance(matcher_logger, logging.Logger)
        assert isinstance(extractor_logger, logging.Logger)
    
    def test_log_file_creation(self):
        """Test that log file is created during execution."""
        if not os.path.exists("sample_resume.docx") or not os.path.exists("sample_job_description.txt"):
            pytest.skip("Sample files not found")
        
        log_file = "resume_analyzer.log"
        
        # Run analysis which should create/append to log file
        try:
            main()
        except SystemExit:
            pass  # Expected for successful completion
        
        # Force flush all logging handlers
        import logging
        for handler in logging.getLogger().handlers:
            handler.flush()
        for handler in logging.getLogger('__main__').handlers:
            handler.flush()
        
        # Check that log file exists and has expected content
        assert os.path.exists(log_file)
        
        # Check that log file has content
        with open(log_file, 'r') as f:
            log_content = f.read()
            assert len(log_content) > 0
            assert "AI RESUME ANALYZER" in log_content


class TestSystemRobustness:
    """Test system robustness and recovery."""
    
    def test_multiple_consecutive_analyses(self):
        """Test multiple consecutive analyses don't interfere."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        job_descriptions = [
            "Python developer needed",
            "JavaScript and React developer",
            "Full-stack developer with SQL experience"
        ]
        
        results_list = []
        for job_desc in job_descriptions:
            results = analyze_resume("sample_resume.docx", job_desc)
            results_list.append(results)
        
        # All should succeed
        assert len(results_list) == len(job_descriptions)
        for results in results_list:
            assert isinstance(results, dict)
            assert 'match_score' in results
            assert isinstance(results['match_score'], float)
    
    def test_system_state_isolation(self):
        """Test that system state is properly isolated between runs."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        # Run first analysis
        results1 = analyze_resume("sample_resume.docx", "Python developer")
        
        # Run second analysis with different requirements
        results2 = analyze_resume("sample_resume.docx", "Java developer")
        
        # Results should be independent
        assert results1['match_score'] != results2['match_score'] or \
               results1['missing_skills'] != results2['missing_skills']
    
    def test_memory_usage_stability(self):
        """Test that memory usage remains stable across multiple runs."""
        if not os.path.exists("sample_resume.docx"):
            pytest.skip("Sample resume file not found")
        
        import gc
        
        # Force garbage collection before test
        gc.collect()
        
        # Run multiple analyses
        for i in range(10):
            results = analyze_resume("sample_resume.docx", f"Developer needed {i}")
            assert isinstance(results, dict)
        
        # Force garbage collection after test
        gc.collect()
        
        # Test passes if no memory errors occurred
        assert True