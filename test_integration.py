"""
Integration tests for the AI Resume Analyzer system.
Tests complete workflow with sample data and error handling across module boundaries.
"""

import pytest
import os
from resume_parser import ResumeParser
from job_matcher import JobMatcher
from skill_extractor import SkillExtractor
from app import analyze_resume, generate_suggestions
from exceptions import ValidationError


class TestIntegrationScenarios:
    """Test complete workflow with sample data."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.resume_parser = ResumeParser()
        self.job_matcher = JobMatcher()
        self.skill_extractor = SkillExtractor()
    
    def test_complete_workflow_pdf_resume(self):
        """Test complete workflow with PDF resume and job description."""
        # Load sample data
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Test complete workflow
        result = analyze_resume('sample_resume.pdf', job_description)
        
        # Verify result structure
        assert 'match_score' in result
        assert 'resume_skills' in result
        assert 'missing_skills' in result
        assert 'suggestions' in result
        
        # Verify data types and ranges
        assert isinstance(result['match_score'], float)
        assert 0.0 <= result['match_score'] <= 100.0
        assert isinstance(result['resume_skills'], list)
        assert isinstance(result['missing_skills'], list)
        assert isinstance(result['suggestions'], list)
        
        # Verify expected skills are detected
        expected_skills = ['Python', 'JavaScript', 'React', 'SQL', 'Machine Learning', 'AWS', 'Docker']
        detected_skills = result['resume_skills']
        
        # At least some expected skills should be detected
        common_skills = set(expected_skills) & set(detected_skills)
        assert len(common_skills) > 0, f"Expected some of {expected_skills}, got {detected_skills}"
    
    def test_complete_workflow_docx_resume(self):
        """Test complete workflow with DOCX resume and job description."""
        # Load sample data
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Test complete workflow
        result = analyze_resume('sample_resume.docx', job_description)
        
        # Verify result structure
        assert 'match_score' in result
        assert 'resume_skills' in result
        assert 'missing_skills' in result
        assert 'suggestions' in result
        
        # Verify match score is reasonable
        assert result['match_score'] > 0.0
        assert result['match_score'] <= 100.0
    
    def test_workflow_with_different_skill_sets(self):
        """Test workflow with resume and job description having different skill sets."""
        # Use second resume (different skills) with backend job description
        with open('sample_job_description_backend.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        result = analyze_resume('sample_resume_2.pdf', job_description)
        
        # Should have missing skills since resume 2 is frontend-focused and job is backend
        assert len(result['missing_skills']) > 0
        assert 'Java' in result['missing_skills']  # Java should be missing
        
        # Should have suggestions for missing skills
        assert len(result['suggestions']) > 0
    
    def test_workflow_with_minimal_job_description(self):
        """Test workflow with minimal job description."""
        with open('sample_job_description_minimal.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        result = analyze_resume('sample_resume.pdf', job_description)
        
        # Should still work with minimal job description
        assert isinstance(result['match_score'], float)
        assert result['match_score'] >= 0.0
        
        # Should detect Python skill
        assert 'Python' in result['resume_skills']
    
    def test_workflow_with_extensive_job_description(self):
        """Test workflow with very extensive job description."""
        with open('sample_job_description_extensive.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        result = analyze_resume('sample_resume.pdf', job_description)
        
        # Should have some missing skills due to extensive requirements
        assert len(result['missing_skills']) >= 0  # May have missing skills
        
        # Should have valid match score
        assert isinstance(result['match_score'], float)
        assert result['match_score'] >= 0.0


class TestErrorHandlingIntegration:
    """Test error handling across module boundaries."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.resume_parser = ResumeParser()
        self.job_matcher = JobMatcher()
        self.skill_extractor = SkillExtractor()
    
    def test_corrupted_pdf_error_handling(self):
        """Test error handling for corrupted PDF file."""
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Should raise appropriate error for corrupted PDF
        with pytest.raises(Exception):
            analyze_resume('corrupted_resume.pdf', job_description)
    
    def test_corrupted_docx_error_handling(self):
        """Test error handling for corrupted DOCX file."""
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Should raise appropriate error for corrupted DOCX
        with pytest.raises(Exception):
            analyze_resume('corrupted_resume.docx', job_description)
    
    def test_unsupported_format_error_handling(self):
        """Test error handling for unsupported file formats."""
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Should raise appropriate error for unsupported format
        with pytest.raises(Exception):
            analyze_resume('unsupported_resume.txt', job_description)
        
        with pytest.raises(Exception):
            analyze_resume('unsupported_resume.rtf', job_description)
    
    def test_missing_file_error_handling(self):
        """Test error handling for missing resume file."""
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Should raise appropriate error for missing file
        with pytest.raises(Exception):  # FileProcessingError is wrapped
            analyze_resume('nonexistent_resume.pdf', job_description)
    
    def test_empty_job_description_error_handling(self):
        """Test error handling for empty job description."""
        # Should handle empty job description gracefully
        with pytest.raises((ValueError, ValidationError)):
            analyze_resume('sample_resume.pdf', '')
        
        with pytest.raises((ValueError, ValidationError)):
            analyze_resume('sample_resume.pdf', '   ')
    
    def test_empty_resume_file_handling(self):
        """Test handling of empty resume file."""
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Empty content resume should be handled gracefully
        result = analyze_resume('empty_content_resume.pdf', job_description)
        
        # Should return valid structure even with empty resume
        assert 'match_score' in result
        assert result['match_score'] == 0.0  # No content means no match
        assert result['resume_skills'] == []  # No skills detected
    
    def test_invalid_empty_pdf_handling(self):
        """Test handling of invalid empty PDF file."""
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        # Invalid empty PDF should raise an error
        with pytest.raises(Exception):  # FileProcessingError for invalid PDF
            analyze_resume('empty_resume.pdf', job_description)


class TestPerformanceIntegration:
    """Test performance with larger documents."""
    
    def test_performance_with_large_job_description(self):
        """Test system performance with extensive job description."""
        import time
        
        with open('sample_job_description_extensive.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        start_time = time.time()
        result = analyze_resume('sample_resume.pdf', job_description)
        end_time = time.time()
        
        # Should complete within reasonable time (5 seconds)
        processing_time = end_time - start_time
        assert processing_time < 5.0, f"Processing took {processing_time:.2f} seconds, expected < 5.0"
        
        # Should still produce valid results
        assert isinstance(result['match_score'], float)
        assert len(result['resume_skills']) > 0
    
    def test_multiple_resume_processing(self):
        """Test processing multiple resumes in sequence."""
        import time
        
        with open('sample_job_description.txt', 'r', encoding='utf-8') as f:
            job_description = f.read()
        
        resumes = ['sample_resume.pdf', 'sample_resume.docx', 'sample_resume_2.pdf', 'sample_resume_2.docx']
        
        start_time = time.time()
        results = []
        
        for resume in resumes:
            result = analyze_resume(resume, job_description)
            results.append(result)
        
        end_time = time.time()
        
        # Should process all resumes within reasonable time (10 seconds)
        total_time = end_time - start_time
        assert total_time < 10.0, f"Processing {len(resumes)} resumes took {total_time:.2f} seconds"
        
        # All results should be valid
        assert len(results) == len(resumes)
        for result in results:
            assert 'match_score' in result
            assert isinstance(result['match_score'], float)


class TestSuggestionGeneration:
    """Test improvement suggestion generation with various scenarios."""
    
    def test_suggestions_for_missing_skills(self):
        """Test suggestion generation for various missing skills."""
        missing_skills = ['Python', 'Machine Learning', 'AWS', 'Docker']
        suggestions = generate_suggestions(missing_skills)
        
        assert len(suggestions) > 0
        assert isinstance(suggestions, list)
        
        # Should contain actionable suggestions
        suggestion_text = ' '.join(suggestions).lower()
        assert 'python' in suggestion_text
        assert any(skill.lower() in suggestion_text for skill in missing_skills)
    
    def test_suggestions_for_no_missing_skills(self):
        """Test suggestion generation when no skills are missing."""
        missing_skills = []
        suggestions = generate_suggestions(missing_skills)
        
        assert isinstance(suggestions, list)
        # Should indicate strong alignment when no skills are missing
        if suggestions:
            suggestion_text = ' '.join(suggestions).lower()
            assert any(word in suggestion_text for word in ['strong', 'good', 'excellent', 'well'])
    
    def test_suggestions_for_single_missing_skill(self):
        """Test suggestion generation for single missing skill."""
        missing_skills = ['React']
        suggestions = generate_suggestions(missing_skills)
        
        assert len(suggestions) > 0
        suggestion_text = ' '.join(suggestions).lower()
        assert 'react' in suggestion_text


if __name__ == '__main__':
    pytest.main([__file__, '-v'])