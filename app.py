"""
AI Resume Analyzer and Job Match Scoring System

Main application entry point that orchestrates resume analysis workflow.
Coordinates resume parsing, skill extraction, and job matching functionality.
"""

from resume_parser import ResumeParser
from job_matcher import JobMatcher
from skill_extractor import SkillExtractor
from exceptions import ResumeAnalysisError, FileProcessingError, TextAnalysisError, ValidationError, SystemError
from typing import Dict, List, Any, Optional
import os
import logging
import sys
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('resume_analyzer.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def validate_job_description(job_description: str) -> str:
    """
    Validate and preprocess job description text for NLP analysis.
    
    Args:
        job_description: Raw job description text
        
    Returns:
        Preprocessed job description text
        
    Raises:
        ValidationError: If job description is empty or invalid
    """
    try:
        logger.debug("Validating job description input")
        
        if job_description is None:
            raise ValidationError("Job description cannot be None")
        
        if not job_description.strip():
            raise ValidationError("Job description cannot be empty")
        
        # Preprocess for NLP analysis
        processed_text = job_description.strip()
        
        logger.info(f"Job description validated successfully ({len(processed_text)} characters)")
        return processed_text
        
    except Exception as e:
        if isinstance(e, ValidationError):
            logger.error(f"Job description validation failed: {str(e)}")
            raise
        logger.error(f"Unexpected error validating job description: {str(e)}")
        raise ValidationError(f"Job description validation failed: {str(e)}")


def analyze_resume(resume_path: str, job_description: str) -> Dict[str, Any]:
    """
    Analyze a resume against a job description and return comprehensive results.
    
    Args:
        resume_path: Path to the resume file (PDF or DOCX)
        job_description: Job description text to match against
        
    Returns:
        Dictionary containing match score, skills, and suggestions
        
    Raises:
        ResumeAnalysisError: If analysis fails at any stage
    """
    analysis_start_time = datetime.now()
    logger.info(f"Starting resume analysis for: {resume_path}")
    
    try:
        # Validate job description
        validated_job_description = validate_job_description(job_description)
        
        # Initialize components with error handling
        try:
            parser = ResumeParser()
            matcher = JobMatcher()
            extractor = SkillExtractor()
            logger.debug("All components initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize components: {str(e)}")
            raise SystemError(f"System initialization failed: {str(e)}")
        
        # Parse resume with graceful error handling
        try:
            resume_text = parser.parse_resume(resume_path)
            if not resume_text.strip():
                logger.warning("Resume parsing returned empty text")
                # Continue with empty text - let other components handle gracefully
        except FileProcessingError as e:
            logger.error(f"Resume parsing failed: {str(e)}")
            raise  # Re-raise file processing errors
        except Exception as e:
            logger.error(f"Unexpected error during resume parsing: {str(e)}")
            raise FileProcessingError(f"Resume parsing failed: {str(e)}")
        
        # Calculate match score with error handling
        try:
            match_score = matcher.get_match_score(resume_text, validated_job_description)
        except TextAnalysisError as e:
            logger.error(f"Match score calculation failed: {str(e)}")
            # Graceful degradation - set score to 0 and continue
            match_score = 0.0
            logger.warning("Using fallback match score of 0.0")
        except Exception as e:
            logger.error(f"Unexpected error calculating match score: {str(e)}")
            match_score = 0.0
            logger.warning("Using fallback match score of 0.0")
        
        # Extract skills with error handling
        try:
            resume_skills = extractor.extract_skills(resume_text)
            missing_skills = extractor.find_missing_skills(resume_skills, validated_job_description)
        except TextAnalysisError as e:
            logger.error(f"Skill extraction failed: {str(e)}")
            # Graceful degradation - use empty lists
            resume_skills = []
            missing_skills = []
            logger.warning("Using empty skill lists due to extraction failure")
        except Exception as e:
            logger.error(f"Unexpected error during skill extraction: {str(e)}")
            resume_skills = []
            missing_skills = []
            logger.warning("Using empty skill lists due to unexpected error")
        
        # Generate suggestions with error handling
        try:
            suggestions = generate_suggestions(missing_skills)
        except Exception as e:
            logger.error(f"Suggestion generation failed: {str(e)}")
            suggestions = ["Unable to generate suggestions due to system error"]
        
        analysis_end_time = datetime.now()
        analysis_duration = (analysis_end_time - analysis_start_time).total_seconds()
        
        results = {
            'match_score': match_score,
            'resume_skills': resume_skills,
            'missing_skills': missing_skills,
            'suggestions': suggestions,
            'analysis_duration': analysis_duration,
            'timestamp': analysis_end_time.isoformat()
        }
        
        logger.info(f"Resume analysis completed successfully in {analysis_duration:.2f} seconds")
        return results
        
    except (ValidationError, FileProcessingError) as e:
        # These are expected error types - re-raise them
        logger.error(f"Analysis failed with expected error: {str(e)}")
        raise
    except Exception as e:
        # Unexpected errors - wrap in SystemError
        logger.error(f"Unexpected error during analysis: {str(e)}")
        raise SystemError(f"Resume analysis failed: {str(e)}")


def generate_suggestions(missing_skills: List[str]) -> List[str]:
    """
    Generate improvement suggestions based on missing skills.
    
    Args:
        missing_skills: List of skills missing from resume
        
    Returns:
        List of actionable improvement suggestions
        
    Raises:
        SystemError: If suggestion generation fails
    """
    try:
        logger.debug(f"Generating suggestions for {len(missing_skills)} missing skills")
        
        if not missing_skills:
            return ["Your resume shows strong alignment with the job requirements!"]
        
        suggestions = []
        
        # Primary suggestion about missing skills
        if len(missing_skills) == 1:
            suggestions.append(f"Consider adding experience with {missing_skills[0]} to strengthen your profile")
        else:
            suggestions.append(f"Consider adding experience with: {', '.join(missing_skills)}")
        
        # Prioritization advice for many missing skills
        if len(missing_skills) > 3:
            suggestions.append("Focus on the most relevant skills for this position first")
            suggestions.append("Consider taking online courses or certifications for key missing skills")
        
        # Specific advice based on skill categories
        tech_skills = [skill for skill in missing_skills if skill.lower() in 
                       ['python', 'java', 'javascript', 'react', 'node.js']]
        cloud_skills = [skill for skill in missing_skills if skill.lower() in 
                        ['aws', 'docker']]
        data_skills = [skill for skill in missing_skills if skill.lower() in 
                       ['sql', 'mongodb', 'machine learning']]
        
        if tech_skills:
            suggestions.append("Include specific projects or examples demonstrating programming skills")
        
        if cloud_skills:
            suggestions.append("Consider highlighting any cloud deployment or containerization experience")
        
        if data_skills:
            suggestions.append("Showcase any data analysis, database management, or ML projects")
        
        # General advice
        suggestions.append("Update your resume to include relevant keywords from the job description")
        
        logger.info(f"Generated {len(suggestions)} suggestions")
        return suggestions
        
    except Exception as e:
        logger.error(f"Error generating suggestions: {str(e)}")
        raise SystemError(f"Failed to generate improvement suggestions: {str(e)}")


def display_results(results: Dict[str, Any]) -> None:
    """
    Display analysis results in a structured, user-friendly format.
    
    Args:
        results: Analysis results dictionary
        
    Raises:
        SystemError: If result display fails
    """
    try:
        logger.debug("Displaying analysis results")
        
        print("=" * 60)
        print("AI RESUME ANALYZER - ANALYSIS RESULTS")
        print("=" * 60)
        
        print(f"\n📊 JOB MATCH SCORE: {results['match_score']:.1f}%")
        
        print(f"\n✅ DETECTED SKILLS ({len(results['resume_skills'])}):")
        if results['resume_skills']:
            for skill in sorted(results['resume_skills']):
                print(f"  • {skill}")
        else:
            print("  No technical skills detected")
        
        print(f"\n❌ MISSING SKILLS ({len(results['missing_skills'])}):")
        if results['missing_skills']:
            for skill in sorted(results['missing_skills']):
                print(f"  • {skill}")
        else:
            print("  All required skills present!")
        
        print(f"\n💡 IMPROVEMENT SUGGESTIONS:")
        for suggestion in results['suggestions']:
            print(f"  • {suggestion}")
        
        # Display analysis metadata if available
        if 'analysis_duration' in results:
            print(f"\n⏱️  Analysis completed in {results['analysis_duration']:.2f} seconds")
        
        if 'timestamp' in results:
            print(f"📅 Analysis timestamp: {results['timestamp']}")
        
        print("\n" + "=" * 60)
        logger.info("Results displayed successfully")
        
    except Exception as e:
        logger.error(f"Error displaying results: {str(e)}")
        raise SystemError(f"Failed to display analysis results: {str(e)}")


def main(exit_on_error: bool = True) -> None:
    """
    Main execution function - runs analysis with sample data.
    
    Args:
        exit_on_error: Whether to call sys.exit() on errors (default: True)
    
    Raises:
        SystemError: If main execution fails
    """
    try:
        logger.info("=" * 60)
        logger.info("AI RESUME ANALYZER - STARTING APPLICATION")
        logger.info("=" * 60)
        
        # Sample data paths
        resume_path = "sample_resume.docx"
        job_description_path = "sample_job_description.txt"
        
        print("Starting AI Resume Analyzer...")
        print(f"Analyzing resume: {resume_path}")
        print(f"Using job description: {job_description_path}")
        
        # Validate input files exist
        if not os.path.exists(resume_path):
            error_msg = f"Resume file not found: {resume_path}"
            logger.error(error_msg)
            raise FileProcessingError(error_msg)
        
        if not os.path.exists(job_description_path):
            error_msg = f"Job description file not found: {job_description_path}"
            logger.error(error_msg)
            raise FileProcessingError(error_msg)
        
        # Load job description from file
        try:
            with open(job_description_path, 'r', encoding='utf-8') as f:
                job_description = f.read()
            logger.info(f"Loaded job description ({len(job_description)} characters)")
        except Exception as e:
            error_msg = f"Failed to read job description file: {str(e)}"
            logger.error(error_msg)
            raise FileProcessingError(error_msg)
        
        # Perform analysis
        results = analyze_resume(resume_path, job_description)
        
        # Display results
        display_results(results)
        
        logger.info("Application completed successfully")
        
    except ResumeAnalysisError as e:
        # These are our custom exceptions - display user-friendly message
        error_msg = f"Analysis Error: {str(e)}"
        print(f"\n❌ {error_msg}")
        print("Please check your input files and try again.")
        logger.error(error_msg)
        if exit_on_error:
            sys.exit(1)
        else:
            return
        
    except Exception as e:
        # Unexpected system errors
        error_msg = f"Unexpected system error: {str(e)}"
        print(f"\n❌ System Error: An unexpected error occurred.")
        print("Please check the log file for details and try again.")
        logger.error(error_msg)
        if exit_on_error:
            sys.exit(1)
        else:
            return


if __name__ == "__main__":
    main()