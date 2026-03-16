"""
Skill Extractor Module

Identifies technical skills from text using pattern matching.
Supports comprehensive skill detection and missing skills analysis.
"""

import re
import logging
from typing import List, Set, Dict
from exceptions import TextAnalysisError

# Configure logging
logger = logging.getLogger(__name__)


class SkillExtractor:
    """
    Extracts technical skills from text using regex pattern matching.
    
    Supports detection of programming languages, frameworks, databases,
    cloud services, and other technical skills.
    """
    
    def __init__(self):
        """Initialize skill patterns for detection."""
        self.skill_patterns = {
            'Python': [r'\bpython\b', r'\bpy\b'],
            'Java': [r'\bjava\b', r'\bjava\s+\d+\b'],
            'JavaScript': [r'\bjavascript\b', r'\bjs\b', r'\bnode\.?js\b'],
            'React': [r'\breact\b', r'\breact\.js\b', r'\breactjs\b'],
            'Node.js': [r'\bnode\.?js\b', r'\bnodejs\b'],
            'SQL': [r'\bsql\b', r'\bmysql\b', r'\bpostgresql\b', r'\bsqlite\b'],
            'MongoDB': [r'\bmongodb\b', r'\bmongo\b'],
            'AWS': [r'\baws\b', r'\bamazon\s+web\s+services\b'],
            'Docker': [r'\bdocker\b', r'\bcontainer\b', r'\bcontainerization\b'],
            'REST APIs': [r'\brest\b', r'\brest\s+api\b', r'\brestful\b', r'\bapi\b'],
            'Machine Learning': [r'\bmachine\s+learning\b', r'\bml\b', r'\bscikit-learn\b', 
                               r'\btensorflow\b', r'\bpytorch\b', r'\bkeras\b']
        }
    
    def extract_skills(self, text: str) -> List[str]:
        """
        Extract all detected skills from text.
        
        Args:
            text: Text to analyze for skills
            
        Returns:
            List of detected skills (deduplicated)
            
        Raises:
            TextAnalysisError: If skill extraction fails
        """
        try:
            if not text or not text.strip():
                logger.debug("Empty text provided for skill extraction")
                return []
            
            logger.debug(f"Extracting skills from text of length {len(text)}")
            
            detected_skills = set()
            text_lower = text.lower()
            
            for skill_name, patterns in self.skill_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, text_lower, re.IGNORECASE):
                        detected_skills.add(skill_name)
                        logger.debug(f"Detected skill: {skill_name} using pattern: {pattern}")
                        break  # Found this skill, no need to check other patterns
            
            skills_list = sorted(list(detected_skills))
            logger.info(f"Extracted {len(skills_list)} skills: {skills_list}")
            return skills_list
            
        except Exception as e:
            logger.error(f"Error extracting skills: {str(e)}")
            raise TextAnalysisError(f"Failed to extract skills from text: {str(e)}")
    
    def find_missing_skills(self, resume_skills: List[str], job_description: str) -> List[str]:
        """
        Find skills mentioned in job description but missing from resume.
        
        Args:
            resume_skills: List of skills detected in resume
            job_description: Job description text to analyze
            
        Returns:
            List of missing skills
            
        Raises:
            TextAnalysisError: If missing skills analysis fails
        """
        try:
            if not job_description or not job_description.strip():
                logger.debug("Empty job description provided for missing skills analysis")
                return []
            
            logger.debug(f"Analyzing missing skills for {len(resume_skills)} resume skills")
            
            # Extract skills from job description
            job_skills = self.extract_skills(job_description)
            logger.debug(f"Found {len(job_skills)} skills in job description: {job_skills}")
            
            # Find skills in job description but not in resume
            resume_skills_set = set(skill.lower() for skill in resume_skills)
            missing_skills = []
            
            for skill in job_skills:
                if skill.lower() not in resume_skills_set:
                    missing_skills.append(skill)
            
            missing_skills_sorted = sorted(missing_skills)
            logger.info(f"Identified {len(missing_skills_sorted)} missing skills: {missing_skills_sorted}")
            return missing_skills_sorted
            
        except Exception as e:
            if isinstance(e, TextAnalysisError):
                raise
            logger.error(f"Error finding missing skills: {str(e)}")
            raise TextAnalysisError(f"Failed to analyze missing skills: {str(e)}")