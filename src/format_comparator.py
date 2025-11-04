"""
Format Comparison Module

Compares text against all document format standards simultaneously to identify
the best format match and provide gap analysis for each format type.
"""

import re
from typing import Dict, List, Any, Tuple
from collections import defaultdict


class FormatComparator:
    """Compares text against multiple document format standards."""

    def __init__(self):
        """Initialize format standards and detection patterns."""
        self.format_standards = self._initialize_format_standards()
        self.format_patterns = self._initialize_format_patterns()

    def _initialize_format_standards(self) -> Dict[str, Dict[str, Any]]:
        """Initialize standards for different document formats."""
        return {
            'resume': {
                'name': 'Resume/CV',
                'typical_word_count': (300, 800),
                'typical_sections': ['experience', 'education', 'skills', 'summary'],
                'bullet_points': True,
                'formal_tone': True,
                'personal_pronouns': False,
                'contact_info': True,
                'dates': True,
                'quantifiable_achievements': True,
                'paragraph_style': 'bullets',
                'typical_length_pages': 2,
            },
            'cover_letter': {
                'name': 'Cover Letter',
                'typical_word_count': (250, 400),
                'typical_sections': ['greeting', 'introduction', 'body', 'conclusion'],
                'bullet_points': False,
                'formal_tone': True,
                'personal_pronouns': True,
                'contact_info': True,
                'dates': False,
                'quantifiable_achievements': True,
                'paragraph_style': 'narrative',
                'typical_length_pages': 1,
            },
            'mla_paper': {
                'name': 'MLA Academic Paper',
                'typical_word_count': (1000, 5000),
                'typical_sections': ['introduction', 'body', 'conclusion', 'works cited'],
                'bullet_points': False,
                'formal_tone': True,
                'personal_pronouns': False,
                'contact_info': False,
                'dates': False,
                'quantifiable_achievements': False,
                'paragraph_style': 'academic',
                'typical_length_pages': 5,
            },
            'essay': {
                'name': 'Standard Essay',
                'typical_word_count': (500, 2000),
                'typical_sections': ['introduction', 'body', 'conclusion'],
                'bullet_points': False,
                'formal_tone': True,
                'personal_pronouns': False,
                'contact_info': False,
                'dates': False,
                'quantifiable_achievements': False,
                'paragraph_style': 'academic',
                'typical_length_pages': 3,
            },
            'business_letter': {
                'name': 'Business Letter',
                'typical_word_count': (200, 500),
                'typical_sections': ['greeting', 'purpose', 'details', 'closing'],
                'bullet_points': False,
                'formal_tone': True,
                'personal_pronouns': True,
                'contact_info': True,
                'dates': True,
                'quantifiable_achievements': False,
                'paragraph_style': 'business',
                'typical_length_pages': 1,
            },
            'email': {
                'name': 'Email',
                'typical_word_count': (50, 300),
                'typical_sections': ['greeting', 'body', 'closing'],
                'bullet_points': True,
                'formal_tone': False,
                'personal_pronouns': True,
                'contact_info': False,
                'dates': False,
                'quantifiable_achievements': False,
                'paragraph_style': 'concise',
                'typical_length_pages': 1,
            },
            'blog_post': {
                'name': 'Blog Post',
                'typical_word_count': (500, 2000),
                'typical_sections': ['introduction', 'body', 'conclusion'],
                'bullet_points': True,
                'formal_tone': False,
                'personal_pronouns': True,
                'contact_info': False,
                'dates': False,
                'quantifiable_achievements': False,
                'paragraph_style': 'conversational',
                'typical_length_pages': 2,
            },
            'technical_doc': {
                'name': 'Technical Documentation',
                'typical_word_count': (500, 3000),
                'typical_sections': ['overview', 'requirements', 'implementation', 'examples'],
                'bullet_points': True,
                'formal_tone': True,
                'personal_pronouns': False,
                'contact_info': False,
                'dates': False,
                'quantifiable_achievements': False,
                'paragraph_style': 'technical',
                'typical_length_pages': 5,
            },
            'linkedin_post': {
                'name': 'LinkedIn Post/Profile',
                'typical_word_count': (100, 500),
                'typical_sections': ['hook', 'body', 'call_to_action'],
                'bullet_points': True,
                'formal_tone': False,
                'personal_pronouns': True,
                'contact_info': False,
                'dates': False,
                'quantifiable_achievements': True,
                'paragraph_style': 'social',
                'typical_length_pages': 1,
            },
        }

    def _initialize_format_patterns(self) -> Dict[str, List[Tuple[str, float]]]:
        """Initialize detection patterns for each format type."""
        return {
            'resume': [
                (r'\b(experience|education|skills|certifications?|achievements?)\s*:?\s*$', 10),
                (r'\b(january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{4}', 8),
                (r'^\s*[•\-\*]\s+', 7),  # Bullet points
                (r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', 5),  # Phone number
                (r'\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b', 5),  # Email
                (r'\b(managed|developed|created|led|implemented|achieved|increased|decreased|improved)\b', 6),
                (r'\d+%|\$\d+|[0-9]+\+', 5),  # Metrics
            ],
            'cover_letter': [
                (r'\b(dear|to whom it may concern|hiring manager)\b', 10),
                (r'\b(sincerely|best regards|cordially|respectfully)\b', 8),
                (r'\b(i am|i would|i have|i believe)\b', 7),
                (r'\b(position|opportunity|role|application)\b', 6),
                (r'\b(company|organization|firm|team)\b', 5),
            ],
            'mla_paper': [
                (r'\b(according to|states that|argues that|claims that)\b', 8),
                (r'\b(furthermore|moreover|in addition|consequently)\b', 7),
                (r'\([^)]+\d+\)', 10),  # Citations
                (r'\bworks cited\b', 15),
                (r'\b(thesis|argument|evidence|analysis)\b', 6),
            ],
            'essay': [
                (r'\b(introduction|conclusion|in conclusion|to summarize)\b', 8),
                (r'\b(firstly|secondly|finally|in addition)\b', 6),
                (r'\b(thesis|argument|point|perspective)\b', 5),
                (r'\b(however|therefore|thus|hence)\b', 5),
            ],
            'business_letter': [
                (r'\b(dear|to whom it may concern)\b', 10),
                (r'\b(sincerely|best regards|cordially)\b', 10),
                (r'^\d{1,2}/\d{1,2}/\d{2,4}', 8),  # Date
                (r'\b(regarding|concerning|reference|re:)\b', 7),
                (r'\b(please|kindly|request|inform)\b', 6),
            ],
            'email': [
                (r'\b(hi|hello|hey|greetings)\b', 10),
                (r'\b(thanks|thank you|regards|best)\b', 8),
                (r'\b(fyi|asap|btw|etc)\b', 7),
                (r'\b(attached|please find|let me know)\b', 6),
            ],
            'blog_post': [
                (r'\b(you|your|we|our)\b', 8),
                (r'\b(today|recently|ever wondered|imagine)\b', 7),
                (r'!+', 6),  # Exclamation points
                (r'\?+', 5),  # Questions
                (r'\b(check out|learn more|discover|explore)\b', 6),
            ],
            'technical_doc': [
                (r'\b(function|method|class|variable|parameter)\b', 10),
                (r'\b(syntax|example|usage|implementation)\b', 8),
                (r'```|`[^`]+`', 10),  # Code blocks
                (r'\b(note:|warning:|tip:)\b', 7),
                (r'\b(version|requires|dependencies|installation)\b', 6),
            ],
            'linkedin_post': [
                (r'\b(excited to|proud to|happy to|thrilled to)\b', 10),
                (r'#\w+', 12),  # Hashtags
                (r'\b(connect|network|opportunity|journey|growth)\b', 7),
                (r'\b(thoughts\?|agree\?|what do you think\?)\b', 8),
                (r'\b(achieved|accomplished|led|managed|grew)\b', 6),
            ],
        }

    def compare_all_formats(self, text: str) -> Dict[str, Any]:
        """
        Compare text against all format standards simultaneously.

        Args:
            text: The text to analyze

        Returns:
            Comprehensive comparison results including best match and gap analysis
        """
        word_count = len(text.split())
        has_bullet_points = bool(re.search(r'^\s*[•\-\*]\s+', text, re.MULTILINE))
        has_contact = bool(re.search(r'\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b', text, re.IGNORECASE))
        has_dates = bool(re.search(r'\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b(january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{4}\b', text, re.IGNORECASE))
        has_metrics = bool(re.search(r'\d+%|\$\d+|[0-9]+\+', text))

        format_scores = {}

        for format_id, standards in self.format_standards.items():
            score = self._calculate_format_score(
                text, format_id, standards, word_count,
                has_bullet_points, has_contact, has_dates, has_metrics
            )
            format_scores[format_id] = score

        # Find best match
        best_format = max(format_scores.items(), key=lambda x: x[1]['compatibility_score'])

        # Generate gap analysis for each format
        gap_analyses = {}
        for format_id, score_data in format_scores.items():
            gap_analyses[format_id] = self._generate_gap_analysis(
                text, format_id, self.format_standards[format_id], score_data
            )

        return {
            'best_match': {
                'format_id': best_format[0],
                'format_name': self.format_standards[best_format[0]]['name'],
                'compatibility_score': best_format[1]['compatibility_score'],
            },
            'all_scores': format_scores,
            'gap_analyses': gap_analyses,
            'text_characteristics': {
                'word_count': word_count,
                'has_bullet_points': has_bullet_points,
                'has_contact_info': has_contact,
                'has_dates': has_dates,
                'has_metrics': has_metrics,
            },
            'recommendations': self._generate_format_recommendations(
                best_format[0], format_scores
            ),
        }

    def _calculate_format_score(self, text: str, format_id: str, standards: Dict,
                                word_count: int, has_bullets: bool, has_contact: bool,
                                has_dates: bool, has_metrics: bool) -> Dict[str, Any]:
        """Calculate compatibility score for a specific format."""
        score = 0
        max_score = 0
        details = {}

        # Word count check (30 points)
        max_score += 30
        min_words, max_words = standards['typical_word_count']
        if min_words <= word_count <= max_words:
            word_score = 30
        else:
            # Calculate how far off we are
            if word_count < min_words:
                diff = min_words - word_count
                word_score = max(0, 30 - (diff / min_words * 30))
            else:
                diff = word_count - max_words
                word_score = max(0, 30 - (diff / max_words * 30))
        score += word_score
        details['word_count'] = {
            'score': round(word_score, 1),
            'current': word_count,
            'expected': f"{min_words}-{max_words}",
        }

        # Bullet points check (15 points)
        max_score += 15
        if standards['bullet_points'] == has_bullets:
            bullet_score = 15
        else:
            bullet_score = 0
        score += bullet_score
        details['bullet_points'] = {
            'score': bullet_score,
            'current': has_bullets,
            'expected': standards['bullet_points'],
        }

        # Contact info check (10 points)
        max_score += 10
        if standards['contact_info'] == has_contact:
            contact_score = 10
        else:
            contact_score = 0 if standards['contact_info'] else 5  # Less penalty if not needed
        score += contact_score
        details['contact_info'] = {
            'score': contact_score,
            'current': has_contact,
            'expected': standards['contact_info'],
        }

        # Dates check (10 points)
        max_score += 10
        if standards['dates'] == has_dates:
            date_score = 10
        else:
            date_score = 0 if standards['dates'] else 5
        score += date_score
        details['dates'] = {
            'score': date_score,
            'current': has_dates,
            'expected': standards['dates'],
        }

        # Quantifiable achievements check (10 points)
        max_score += 10
        if standards['quantifiable_achievements'] == has_metrics:
            metrics_score = 10
        else:
            metrics_score = 0 if standards['quantifiable_achievements'] else 5
        score += metrics_score
        details['metrics'] = {
            'score': metrics_score,
            'current': has_metrics,
            'expected': standards['quantifiable_achievements'],
        }

        # Pattern matching (25 points)
        max_score += 25
        pattern_score = self._match_format_patterns(text, format_id)
        score += pattern_score
        details['pattern_match'] = {
            'score': pattern_score,
            'description': 'Format-specific language patterns',
        }

        # Calculate final compatibility score (0-100)
        compatibility_score = int((score / max_score) * 100) if max_score > 0 else 0

        return {
            'compatibility_score': compatibility_score,
            'raw_score': score,
            'max_score': max_score,
            'details': details,
        }

    def _match_format_patterns(self, text: str, format_id: str) -> float:
        """Match text against format-specific patterns."""
        if format_id not in self.format_patterns:
            return 0

        patterns = self.format_patterns[format_id]
        total_weight = sum(weight for _, weight in patterns)
        matched_weight = 0

        text_lower = text.lower()

        for pattern, weight in patterns:
            if re.search(pattern, text_lower, re.IGNORECASE | re.MULTILINE):
                matched_weight += weight

        # Scale to 25 points max
        if total_weight > 0:
            return (matched_weight / total_weight) * 25
        return 0

    def _generate_gap_analysis(self, text: str, format_id: str,
                               standards: Dict, score_data: Dict) -> Dict[str, Any]:
        """Generate gap analysis showing what needs to change for this format."""
        gaps = []
        improvements = []

        for metric, data in score_data['details'].items():
            if data['score'] < (25 if metric == 'word_count' else 10):
                if metric == 'word_count':
                    current = data['current']
                    expected = data['expected']
                    if current < int(expected.split('-')[0]):
                        gaps.append(f"Add ~{int(expected.split('-')[0]) - current} words")
                    else:
                        gaps.append(f"Remove ~{current - int(expected.split('-')[1])} words")
                elif metric == 'bullet_points':
                    if data['expected'] and not data['current']:
                        gaps.append("Convert paragraphs to bullet points")
                    elif not data['expected'] and data['current']:
                        gaps.append("Convert bullet points to paragraphs")
                elif metric == 'contact_info':
                    if data['expected'] and not data['current']:
                        gaps.append("Add contact information (email, phone)")
                elif metric == 'dates':
                    if data['expected'] and not data['current']:
                        gaps.append("Add dates (employment, education, etc.)")
                elif metric == 'metrics':
                    if data['expected'] and not data['current']:
                        gaps.append("Add quantifiable achievements (%, $, numbers)")

        # Add format-specific improvements
        if format_id == 'resume':
            if score_data['compatibility_score'] < 70:
                improvements.extend([
                    "Use action verbs (managed, developed, led)",
                    "Include job titles and companies",
                    "Add technical skills section",
                ])
        elif format_id == 'cover_letter':
            if score_data['compatibility_score'] < 70:
                improvements.extend([
                    "Address to hiring manager",
                    "Explain interest in position",
                    "End with call to action",
                ])
        elif format_id == 'blog_post':
            if score_data['compatibility_score'] < 70:
                improvements.extend([
                    "Use conversational tone",
                    "Add subheadings",
                    "Include engaging hook",
                ])

        return {
            'gaps': gaps,
            'improvements': improvements,
            'compatibility_score': score_data['compatibility_score'],
            'status': self._get_gap_status(score_data['compatibility_score']),
        }

    def _get_gap_status(self, score: int) -> str:
        """Get status description from compatibility score."""
        if score >= 80:
            return "✓ Excellent match"
        elif score >= 60:
            return "✓ Good match"
        elif score >= 40:
            return "○ Partial match"
        else:
            return "✗ Poor match"

    def _generate_format_recommendations(self, best_format: str,
                                         all_scores: Dict) -> List[str]:
        """Generate recommendations based on format analysis."""
        recommendations = []

        best_score = all_scores[best_format]['compatibility_score']
        format_name = self.format_standards[best_format]['name']

        recommendations.append(
            f"Best match: {format_name} ({best_score}% compatible)"
        )

        # Find other good matches
        other_matches = [
            (fmt_id, data['compatibility_score'])
            for fmt_id, data in all_scores.items()
            if fmt_id != best_format and data['compatibility_score'] >= 40
        ]
        other_matches.sort(key=lambda x: x[1], reverse=True)

        if other_matches:
            recommendations.append("\nOther possible formats:")
            for fmt_id, score in other_matches[:3]:
                fmt_name = self.format_standards[fmt_id]['name']
                recommendations.append(f"  • {fmt_name}: {score}% compatible")

        # Add improvement suggestion
        if best_score < 80:
            recommendations.append(
                f"\nTo improve {format_name} format compatibility:"
            )
            recommendations.append("  • Review gap analysis below for specific changes")

        return recommendations

    def get_format_requirements(self, format_id: str) -> Dict[str, Any]:
        """Get detailed requirements for a specific format."""
        if format_id not in self.format_standards:
            return {}

        standards = self.format_standards[format_id]
        return {
            'format_name': standards['name'],
            'requirements': {
                'word_count': f"{standards['typical_word_count'][0]}-{standards['typical_word_count'][1]} words",
                'sections': standards['typical_sections'],
                'bullet_points': 'Required' if standards['bullet_points'] else 'Not recommended',
                'tone': 'Formal' if standards['formal_tone'] else 'Conversational',
                'personal_pronouns': 'Use' if standards['personal_pronouns'] else 'Avoid',
                'contact_info': 'Required' if standards['contact_info'] else 'Not needed',
                'dates': 'Required' if standards['dates'] else 'Not needed',
                'metrics': 'Include numbers/percentages' if standards['quantifiable_achievements'] else 'Not essential',
                'style': standards['paragraph_style'],
            }
        }
