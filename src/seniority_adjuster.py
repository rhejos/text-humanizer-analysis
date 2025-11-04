"""
Seniority Level Adjustment Module

Automatically adjusts resume and cover letter content based on target seniority level,
from entry-level to executive positions.
"""

from typing import Dict, List, Any, Tuple
import re


class SeniorityAdjuster:
    """Adjusts document content based on target seniority level."""

    def __init__(self):
        """Initialize seniority level standards and adjustment patterns."""
        self.seniority_levels = self._initialize_seniority_levels()
        self.level_keywords = self._initialize_level_keywords()
        self.tone_adjustments = self._initialize_tone_adjustments()

    def _initialize_seniority_levels(self) -> Dict[str, Dict[str, Any]]:
        """Initialize standards for each seniority level."""
        return {
            'entry': {
                'name': 'Entry Level (0-2 years)',
                'experience_range': (0, 2),
                'focus_areas': ['education', 'coursework', 'internships', 'projects', 'skills', 'enthusiasm'],
                'resume_length_pages': 1,
                'resume_word_count': (200, 400),
                'cover_letter_word_count': (250, 350),
                'tone': 'enthusiastic and eager',
                'key_sections': ['Education', 'Relevant Coursework', 'Projects', 'Internships', 'Skills'],
                'emphasis': 'potential and willingness to learn',
                'language_complexity': 'straightforward',
                'achievements_type': 'academic and project-based',
                'leadership_indicators': 'club leadership, group projects, volunteer work',
            },
            'mid': {
                'name': 'Mid Level (3-5 years)',
                'experience_range': (3, 5),
                'focus_areas': ['experience', 'achievements', 'skills', 'growth', 'impact'],
                'resume_length_pages': 2,
                'resume_word_count': (400, 600),
                'cover_letter_word_count': (300, 400),
                'tone': 'confident and professional',
                'key_sections': ['Professional Experience', 'Key Achievements', 'Technical Skills', 'Education'],
                'emphasis': 'proven track record and expertise',
                'language_complexity': 'professional with technical depth',
                'achievements_type': 'quantified business impact',
                'leadership_indicators': 'project leadership, mentoring, cross-functional work',
            },
            'senior': {
                'name': 'Senior Level (6-10 years)',
                'experience_range': (6, 10),
                'focus_areas': ['leadership', 'strategy', 'major_projects', 'technical_depth', 'mentorship'],
                'resume_length_pages': 2,
                'resume_word_count': (600, 800),
                'cover_letter_word_count': (350, 450),
                'tone': 'authoritative and strategic',
                'key_sections': ['Leadership Experience', 'Strategic Impact', 'Technical Expertise', 'Mentorship'],
                'emphasis': 'strategic thinking and team development',
                'language_complexity': 'sophisticated and nuanced',
                'achievements_type': 'strategic initiatives and team outcomes',
                'leadership_indicators': 'team leadership, architecture decisions, strategic planning',
            },
            'lead': {
                'name': 'Lead/Principal Level (10-15 years)',
                'experience_range': (10, 15),
                'focus_areas': ['technical_leadership', 'architecture', 'influence', 'innovation', 'cross_org'],
                'resume_length_pages': 2,
                'resume_word_count': (700, 900),
                'cover_letter_word_count': (350, 450),
                'tone': 'expert and influential',
                'key_sections': ['Technical Leadership', 'Architecture & Innovation', 'Cross-Org Impact', 'Mentorship'],
                'emphasis': 'technical excellence and organizational influence',
                'language_complexity': 'highly sophisticated',
                'achievements_type': 'organizational transformation and innovation',
                'leadership_indicators': 'technical vision, cross-team leadership, industry influence',
            },
            'director': {
                'name': 'Director Level (15+ years)',
                'experience_range': (15, 25),
                'focus_areas': ['strategic_leadership', 'org_building', 'business_impact', 'vision', 'budget'],
                'resume_length_pages': 2,
                'resume_word_count': (700, 1000),
                'cover_letter_word_count': (400, 500),
                'tone': 'executive and strategic',
                'key_sections': ['Strategic Leadership', 'Organizational Impact', 'Team Development', 'Business Results'],
                'emphasis': 'organizational strategy and business outcomes',
                'language_complexity': 'executive-level',
                'achievements_type': 'P&L impact, organizational growth, strategic initiatives',
                'leadership_indicators': 'department leadership, budget ownership, strategic planning, hiring',
            },
            'executive': {
                'name': 'Executive/C-Suite',
                'experience_range': (15, 40),
                'focus_areas': ['vision', 'transformation', 'P&L', 'board', 'industry_influence', 'company_growth'],
                'resume_length_pages': 2,
                'resume_word_count': (600, 900),
                'cover_letter_word_count': (350, 450),
                'tone': 'visionary and impactful',
                'key_sections': ['Executive Summary', 'Board Experience', 'Organizational Transformation', 'P&L Responsibility'],
                'emphasis': 'vision, transformation, and measurable business impact',
                'language_complexity': 'highly polished executive',
                'achievements_type': 'company transformation, market leadership, strategic vision',
                'leadership_indicators': 'C-suite leadership, board seats, industry recognition, company growth',
            },
        }

    def _initialize_level_keywords(self) -> Dict[str, List[str]]:
        """Initialize keywords typical for each seniority level."""
        return {
            'entry': [
                'coursework', 'projects', 'internship', 'volunteer', 'student organization',
                'learned', 'assisted', 'supported', 'contributed', 'participated',
                'eager', 'motivated', 'passionate', 'enthusiastic',
            ],
            'mid': [
                'delivered', 'implemented', 'developed', 'managed', 'coordinated',
                'achieved', 'improved', 'optimized', 'collaborated', 'led',
                'professional', 'experienced', 'proficient', 'skilled',
            ],
            'senior': [
                'architected', 'designed', 'led', 'mentored', 'established',
                'spearheaded', 'drove', 'pioneered', 'transformed', 'scaled',
                'expert', 'strategic', 'senior', 'advanced',
            ],
            'lead': [
                'architected', 'envisioned', 'influenced', 'pioneered', 'innovated',
                'established standards', 'drove adoption', 'technical vision', 'thought leadership',
                'principal', 'lead', 'expert', 'authority',
            ],
            'director': [
                'directed', 'strategized', 'orchestrated', 'championed', 'built organization',
                'P&L responsibility', 'budget management', 'organizational growth', 'strategic planning',
                'director', 'head of', 'executive', 'strategic',
            ],
            'executive': [
                'transformed', 'envisioned', 'positioned', 'revolutionized', 'governed',
                'board member', 'C-suite', 'executive leadership', 'company-wide', 'market leader',
                'CEO', 'CTO', 'CFO', 'COO', 'VP', 'president',
            ],
        }

    def _initialize_tone_adjustments(self) -> Dict[str, Dict[str, List[Tuple[str, str]]]]:
        """Initialize tone adjustment patterns for each level."""
        return {
            'entry': {
                'soften': [
                    (r'\bI\s+(architected|envisioned|transformed)\b', r'I helped \1'),
                    (r'\bI\s+(led|managed)\s+(\w+\s+)?team', r'I contributed to team'),
                ],
                'strengthen': [
                    (r'\bhelped with\b', 'contributed to'),
                    (r'\bworked on\b', 'developed'),
                ],
            },
            'mid': {
                'soften': [
                    (r'\bI\s+think\b', 'I believe'),
                    (r'\bmaybe\b', ''),
                ],
                'strengthen': [
                    (r'\bhelped\b', 'led'),
                    (r'\bworked on\b', 'delivered'),
                    (r'\bassisted with\b', 'managed'),
                ],
            },
            'senior': {
                'soften': [],
                'strengthen': [
                    (r'\bworked on\b', 'architected'),
                    (r'\bhelped\b', 'led'),
                    (r'\bmanaged\b', 'directed'),
                ],
            },
            'director': {
                'soften': [],
                'strengthen': [
                    (r'\bmanaged\b', 'directed'),
                    (r'\bworked with\b', 'partnered with'),
                    (r'\bimproved\b', 'transformed'),
                ],
            },
            'executive': {
                'soften': [],
                'strengthen': [
                    (r'\bmanaged\b', 'directed'),
                    (r'\bled\b', 'transformed'),
                    (r'\bimproved\b', 'revolutionized'),
                ],
            },
        }

    def analyze_seniority_fit(self, text: str, target_level: str) -> Dict[str, Any]:
        """
        Analyze how well text matches target seniority level.

        Args:
            text: The text to analyze
            target_level: Target seniority level (entry, mid, senior, lead, director, executive)

        Returns:
            Analysis of seniority fit
        """
        if target_level not in self.seniority_levels:
            return {'error': f'Invalid seniority level: {target_level}'}

        target_standards = self.seniority_levels[target_level]
        text_lower = text.lower()

        # Analyze word count
        word_count = len(text.split())
        min_words, max_words = target_standards['resume_word_count']
        word_count_fit = min_words <= word_count <= max_words

        # Check for level-appropriate keywords
        level_keywords = self.level_keywords.get(target_level, [])
        keywords_found = [kw for kw in level_keywords if kw.lower() in text_lower]
        keyword_score = min(100, int((len(keywords_found) / len(level_keywords)) * 100)) if level_keywords else 0

        # Analyze tone
        tone_analysis = self._analyze_tone(text, target_level)

        # Check for required sections
        sections_found = self._check_sections(text, target_standards['key_sections'])

        # Analyze achievement style
        achievement_analysis = self._analyze_achievements(text, target_level)

        # Calculate overall fit
        overall_fit = self._calculate_seniority_fit_score(
            word_count_fit, keyword_score, tone_analysis['score'],
            sections_found['percentage'], achievement_analysis['score']
        )

        return {
            'target_level': target_standards['name'],
            'overall_fit_score': overall_fit,
            'word_count': {
                'current': word_count,
                'target_range': f"{min_words}-{max_words}",
                'fits': word_count_fit,
            },
            'keyword_alignment': {
                'score': keyword_score,
                'found': keywords_found[:5],  # Show first 5
                'total_found': len(keywords_found),
            },
            'tone_analysis': tone_analysis,
            'sections': sections_found,
            'achievement_style': achievement_analysis,
            'recommendations': self._generate_seniority_recommendations(
                target_level, target_standards, word_count_fit, keyword_score,
                tone_analysis, sections_found
            ),
        }

    def adjust_for_seniority(self, text: str, target_level: str) -> Dict[str, Any]:
        """
        Adjust text for target seniority level.

        Args:
            text: Original text
            target_level: Target seniority level

        Returns:
            Adjusted text and analysis
        """
        if target_level not in self.seniority_levels:
            return {'error': f'Invalid seniority level: {target_level}'}

        original_text = text
        adjusted_text = text
        changes_made = []

        target_standards = self.seniority_levels[target_level]
        adjustments = self.tone_adjustments.get(target_level, {})

        # Apply tone adjustments
        if 'strengthen' in adjustments:
            for pattern, replacement in adjustments['strengthen']:
                matches = list(re.finditer(pattern, adjusted_text, re.IGNORECASE))
                if matches:
                    for match in matches:
                        changes_made.append(f"Strengthened: '{match.group()}' → '{replacement}'")
                    adjusted_text = re.sub(pattern, replacement, adjusted_text, flags=re.IGNORECASE)

        if 'soften' in adjustments:
            for pattern, replacement in adjustments['soften']:
                matches = list(re.finditer(pattern, adjusted_text, re.IGNORECASE))
                if matches:
                    for match in matches:
                        changes_made.append(f"Softened: '{match.group()}' → '{replacement}'")
                    adjusted_text = re.sub(pattern, replacement, adjusted_text, flags=re.IGNORECASE)

        # Analyze before and after
        before_analysis = self.analyze_seniority_fit(original_text, target_level)
        after_analysis = self.analyze_seniority_fit(adjusted_text, target_level)

        return {
            'original_text': original_text,
            'adjusted_text': adjusted_text,
            'target_level': target_standards['name'],
            'changes_made': changes_made,
            'before_fit_score': before_analysis['overall_fit_score'],
            'after_fit_score': after_analysis['overall_fit_score'],
            'improvement': after_analysis['overall_fit_score'] - before_analysis['overall_fit_score'],
            'recommendations': after_analysis['recommendations'],
        }

    def _analyze_tone(self, text: str, target_level: str) -> Dict[str, Any]:
        """Analyze if tone matches seniority level."""
        text_lower = text.lower()
        score = 50  # Start at neutral

        # Check for level-appropriate language
        level_keywords = self.level_keywords.get(target_level, [])
        keywords_found = sum(1 for kw in level_keywords if kw.lower() in text_lower)

        if keywords_found > 0:
            score += min(30, keywords_found * 5)

        # Check for inappropriate language for level
        if target_level in ['director', 'executive']:
            # Should not have entry-level language
            entry_words = ['assisted', 'helped with', 'learned', 'student']
            inappropriate_count = sum(1 for word in entry_words if word in text_lower)
            score -= inappropriate_count * 10

        elif target_level == 'entry':
            # Should not have executive language
            exec_words = ['transformed', 'revolutionized', 'P&L', 'board member']
            inappropriate_count = sum(1 for word in exec_words if word in text_lower)
            score -= inappropriate_count * 10

        return {
            'score': max(0, min(100, score)),
            'assessment': self._get_tone_assessment(score),
        }

    def _get_tone_assessment(self, score: int) -> str:
        """Get tone assessment from score."""
        if score >= 80:
            return "✓ Excellent match"
        elif score >= 60:
            return "✓ Good match"
        elif score >= 40:
            return "○ Moderate match"
        else:
            return "✗ Poor match"

    def _check_sections(self, text: str, expected_sections: List[str]) -> Dict[str, Any]:
        """Check for expected sections in text."""
        found_sections = []
        for section in expected_sections:
            # Check for section headers
            if re.search(r'\b' + section.replace(' ', r'\s+') + r'\b', text, re.IGNORECASE):
                found_sections.append(section)

        return {
            'found': found_sections,
            'expected': expected_sections,
            'count': len(found_sections),
            'total': len(expected_sections),
            'percentage': int((len(found_sections) / len(expected_sections)) * 100) if expected_sections else 0,
        }

    def _analyze_achievements(self, text: str, target_level: str) -> Dict[str, Any]:
        """Analyze achievement style for seniority level."""
        # Check for quantifiable metrics
        has_percentages = bool(re.findall(r'\d+%', text))
        has_dollar_amounts = bool(re.findall(r'\$[\d,]+', text))
        has_team_sizes = bool(re.findall(r'team of \d+|led \d+', text, re.IGNORECASE))
        has_timeframes = bool(re.findall(r'\d+\s+(?:months|years)', text, re.IGNORECASE))

        metrics_count = sum([has_percentages, has_dollar_amounts, has_team_sizes, has_timeframes])

        # Higher levels should have more quantification
        expected_metrics = {
            'entry': 1,
            'mid': 2,
            'senior': 3,
            'lead': 3,
            'director': 4,
            'executive': 4,
        }

        expected = expected_metrics.get(target_level, 2)
        score = min(100, int((metrics_count / expected) * 100)) if expected > 0 else 0

        return {
            'score': score,
            'metrics_found': metrics_count,
            'expected_metrics': expected,
            'has_percentages': has_percentages,
            'has_dollar_amounts': has_dollar_amounts,
            'has_team_sizes': has_team_sizes,
            'has_timeframes': has_timeframes,
        }

    def _calculate_seniority_fit_score(self, word_count_fit: bool, keyword_score: int,
                                       tone_score: int, section_score: int,
                                       achievement_score: int) -> int:
        """Calculate overall seniority fit score."""
        score = 0

        # Word count (15 points)
        if word_count_fit:
            score += 15

        # Keywords (25 points)
        score += (keyword_score / 100) * 25

        # Tone (30 points)
        score += (tone_score / 100) * 30

        # Sections (15 points)
        score += (section_score / 100) * 15

        # Achievements (15 points)
        score += (achievement_score / 100) * 15

        return int(score)

    def _generate_seniority_recommendations(self, target_level: str, standards: Dict,
                                           word_count_fit: bool, keyword_score: int,
                                           tone_analysis: Dict, sections: Dict) -> List[str]:
        """Generate recommendations for improving seniority fit."""
        recommendations = []

        # Word count
        if not word_count_fit:
            min_words, max_words = standards['resume_word_count']
            recommendations.append(
                f"Adjust length to {min_words}-{max_words} words for {standards['name']}"
            )

        # Keywords
        if keyword_score < 50:
            recommendations.append(
                f"Use more {target_level}-level keywords: {', '.join(self.level_keywords[target_level][:5])}"
            )

        # Tone
        if tone_analysis['score'] < 60:
            recommendations.append(
                f"Adjust tone to be more {standards['tone']}"
            )

        # Sections
        if sections['percentage'] < 75:
            missing = set(sections['expected']) - set(sections['found'])
            if missing:
                recommendations.append(
                    f"Add these sections: {', '.join(list(missing)[:3])}"
                )

        # Focus areas
        recommendations.append(
            f"Emphasize {standards['emphasis']}"
        )

        # Achievement style
        recommendations.append(
            f"Highlight {standards['achievements_type']}"
        )

        return recommendations

    def get_seniority_guidelines(self, target_level: str) -> Dict[str, Any]:
        """Get detailed guidelines for a seniority level."""
        if target_level not in self.seniority_levels:
            return {}

        return self.seniority_levels[target_level]
