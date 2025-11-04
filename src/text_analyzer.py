"""
Text Analysis Module

Comprehensive text analysis including word counts, readability scores,
vocabulary diversity, and quality assessment.
"""

import re
import math
from typing import Dict, List, Tuple, Any
from collections import Counter


class TextAnalyzer:
    """Analyzes text for various quality metrics and readability scores."""

    def __init__(self):
        """Initialize text analyzer with stop words and quality standards."""
        self.stop_words = self._initialize_stop_words()
        self.quality_standards = self._initialize_quality_standards()

    def _initialize_stop_words(self) -> set:
        """Initialize common English stop words."""
        return {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'will', 'with', 'the', 'this', 'but', 'they', 'have',
            'had', 'what', 'when', 'where', 'who', 'which', 'why', 'how',
            'all', 'each', 'every', 'both', 'few', 'more', 'most', 'other',
            'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so',
            'than', 'too', 'very', 'can', 'could', 'may', 'might', 'must',
            'shall', 'should', 'would', 'i', 'you', 'we', 'me', 'my', 'our',
            'your', 'their', 'them', 'him', 'her', 'his', 'she', 'or', 'if',
            'been', 'being', 'do', 'does', 'did', 'doing', 'am', 'were',
        }

    def _initialize_quality_standards(self) -> Dict[str, Dict[str, Any]]:
        """Initialize quality standards for different document types."""
        return {
            'general': {
                'flesch_ease': {'min': 60, 'max': 80, 'optimal': 70},
                'grade_level': {'min': 8, 'max': 12, 'optimal': 10},
                'sentence_length': {'min': 15, 'max': 20, 'optimal': 17},
                'word_length': {'min': 4, 'max': 6, 'optimal': 5},
                'vocabulary_diversity': {'min': 0.4, 'max': 0.7, 'optimal': 0.55},
            },
            'academic': {
                'flesch_ease': {'min': 30, 'max': 50, 'optimal': 40},
                'grade_level': {'min': 12, 'max': 16, 'optimal': 14},
                'sentence_length': {'min': 20, 'max': 25, 'optimal': 22},
                'word_length': {'min': 5, 'max': 7, 'optimal': 6},
                'vocabulary_diversity': {'min': 0.6, 'max': 0.8, 'optimal': 0.7},
            },
            'business': {
                'flesch_ease': {'min': 50, 'max': 70, 'optimal': 60},
                'grade_level': {'min': 10, 'max': 14, 'optimal': 12},
                'sentence_length': {'min': 12, 'max': 18, 'optimal': 15},
                'word_length': {'min': 4, 'max': 6, 'optimal': 5},
                'vocabulary_diversity': {'min': 0.5, 'max': 0.7, 'optimal': 0.6},
            },
            'casual': {
                'flesch_ease': {'min': 70, 'max': 90, 'optimal': 80},
                'grade_level': {'min': 6, 'max': 10, 'optimal': 8},
                'sentence_length': {'min': 10, 'max': 15, 'optimal': 12},
                'word_length': {'min': 3, 'max': 5, 'optimal': 4},
                'vocabulary_diversity': {'min': 0.4, 'max': 0.6, 'optimal': 0.5},
            },
        }

    def analyze(self, text: str, standard: str = 'general') -> Dict[str, Any]:
        """
        Perform comprehensive text analysis.

        Args:
            text: The text to analyze
            standard: Quality standard to compare against ('general', 'academic', 'business', 'casual')

        Returns:
            Dictionary containing all analysis metrics
        """
        # Basic counts
        word_count = self._count_words(text)
        char_count = len(text)
        char_count_no_spaces = len(text.replace(' ', ''))
        sentence_count = self._count_sentences(text)
        paragraph_count = self._count_paragraphs(text)

        # Get words and sentences
        words = self._extract_words(text)
        sentences = self._extract_sentences(text)

        # Calculate metrics
        avg_word_length = sum(len(word) for word in words) / len(words) if words else 0
        avg_sentence_length = word_count / sentence_count if sentence_count > 0 else 0

        # Vocabulary diversity
        unique_words = len(set(word.lower() for word in words))
        vocabulary_diversity = unique_words / word_count if word_count > 0 else 0

        # Readability scores
        flesch_ease = self._calculate_flesch_ease(text, words, sentences)
        flesch_kincaid_grade = self._calculate_flesch_kincaid_grade(text, words, sentences)

        # Reading time (assuming 200 words per minute)
        reading_time_minutes = word_count / 200
        reading_time_seconds = int((reading_time_minutes % 1) * 60)

        # Most common words (excluding stop words)
        common_words = self._get_common_words(words, limit=10)

        # Quality score
        quality_score = self._calculate_quality_score(
            flesch_ease, flesch_kincaid_grade, avg_sentence_length,
            avg_word_length, vocabulary_diversity, standard
        )

        # Sentence length distribution
        sentence_lengths = [len(s.split()) for s in sentences]
        sentence_length_distribution = self._get_distribution(sentence_lengths)

        # Word length distribution
        word_lengths = [len(word) for word in words]
        word_length_distribution = self._get_distribution(word_lengths)

        return {
            'basic_stats': {
                'word_count': word_count,
                'character_count': char_count,
                'character_count_no_spaces': char_count_no_spaces,
                'sentence_count': sentence_count,
                'paragraph_count': paragraph_count,
                'unique_words': unique_words,
            },
            'averages': {
                'avg_word_length': round(avg_word_length, 2),
                'avg_sentence_length': round(avg_sentence_length, 2),
                'vocabulary_diversity': round(vocabulary_diversity, 2),
            },
            'readability': {
                'flesch_reading_ease': round(flesch_ease, 1),
                'flesch_kincaid_grade': round(flesch_kincaid_grade, 1),
                'readability_level': self._get_readability_level(flesch_ease),
                'grade_interpretation': self._get_grade_interpretation(flesch_kincaid_grade),
            },
            'reading_time': {
                'minutes': int(reading_time_minutes),
                'seconds': reading_time_seconds,
                'total_seconds': int(reading_time_minutes * 60),
                'formatted': f"{int(reading_time_minutes)}m {reading_time_seconds}s",
            },
            'common_words': common_words,
            'distributions': {
                'sentence_lengths': sentence_length_distribution,
                'word_lengths': word_length_distribution,
            },
            'quality': {
                'overall_score': quality_score,
                'standard_used': standard,
                'rating': self._get_quality_rating(quality_score),
                'recommendations': self._get_quality_recommendations(
                    flesch_ease, flesch_kincaid_grade, avg_sentence_length,
                    avg_word_length, vocabulary_diversity, standard
                ),
            },
        }

    def _count_words(self, text: str) -> int:
        """Count words in text."""
        words = re.findall(r'\b\w+\b', text)
        return len(words)

    def _count_sentences(self, text: str) -> int:
        """Count sentences in text."""
        # Split by sentence-ending punctuation
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        return len(sentences)

    def _count_paragraphs(self, text: str) -> int:
        """Count paragraphs in text."""
        paragraphs = text.split('\n\n')
        paragraphs = [p.strip() for p in paragraphs if p.strip()]
        return max(1, len(paragraphs))

    def _extract_words(self, text: str) -> List[str]:
        """Extract all words from text."""
        return re.findall(r'\b\w+\b', text)

    def _extract_sentences(self, text: str) -> List[str]:
        """Extract all sentences from text."""
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]

    def _count_syllables(self, word: str) -> int:
        """
        Count syllables in a word using a simple heuristic.
        This is an approximation and may not be 100% accurate.
        """
        word = word.lower()
        vowels = 'aeiouy'
        syllable_count = 0
        previous_was_vowel = False

        for char in word:
            is_vowel = char in vowels
            if is_vowel and not previous_was_vowel:
                syllable_count += 1
            previous_was_vowel = is_vowel

        # Adjust for silent 'e'
        if word.endswith('e'):
            syllable_count -= 1

        # Ensure at least one syllable
        if syllable_count == 0:
            syllable_count = 1

        return syllable_count

    def _calculate_flesch_ease(self, text: str, words: List[str], sentences: List[str]) -> float:
        """
        Calculate Flesch Reading Ease score.
        Formula: 206.835 - 1.015(total words/total sentences) - 84.6(total syllables/total words)
        Scale: 0-100 (higher = easier to read)
        """
        if not words or not sentences:
            return 0.0

        total_words = len(words)
        total_sentences = len(sentences)
        total_syllables = sum(self._count_syllables(word) for word in words)

        if total_sentences == 0 or total_words == 0:
            return 0.0

        score = 206.835 - 1.015 * (total_words / total_sentences) - 84.6 * (total_syllables / total_words)
        return max(0, min(100, score))

    def _calculate_flesch_kincaid_grade(self, text: str, words: List[str], sentences: List[str]) -> float:
        """
        Calculate Flesch-Kincaid Grade Level.
        Formula: 0.39(total words/total sentences) + 11.8(total syllables/total words) - 15.59
        """
        if not words or not sentences:
            return 0.0

        total_words = len(words)
        total_sentences = len(sentences)
        total_syllables = sum(self._count_syllables(word) for word in words)

        if total_sentences == 0 or total_words == 0:
            return 0.0

        grade = 0.39 * (total_words / total_sentences) + 11.8 * (total_syllables / total_words) - 15.59
        return max(0, grade)

    def _get_readability_level(self, flesch_score: float) -> str:
        """Get readability level description from Flesch score."""
        if flesch_score >= 90:
            return "Very Easy (5th grade)"
        elif flesch_score >= 80:
            return "Easy (6th grade)"
        elif flesch_score >= 70:
            return "Fairly Easy (7th grade)"
        elif flesch_score >= 60:
            return "Standard (8th-9th grade)"
        elif flesch_score >= 50:
            return "Fairly Difficult (10th-12th grade)"
        elif flesch_score >= 30:
            return "Difficult (College)"
        else:
            return "Very Difficult (College graduate)"

    def _get_grade_interpretation(self, grade: float) -> str:
        """Get interpretation of Flesch-Kincaid grade level."""
        if grade <= 6:
            return "Elementary school level"
        elif grade <= 8:
            return "Middle school level"
        elif grade <= 12:
            return "High school level"
        elif grade <= 16:
            return "College level"
        else:
            return "Graduate school level"

    def _get_common_words(self, words: List[str], limit: int = 10) -> List[Tuple[str, int]]:
        """Get most common words excluding stop words."""
        filtered_words = [
            word.lower() for word in words
            if word.lower() not in self.stop_words and len(word) > 2
        ]
        counter = Counter(filtered_words)
        return counter.most_common(limit)

    def _get_distribution(self, values: List[int]) -> Dict[str, Any]:
        """Get statistical distribution of values."""
        if not values:
            return {'min': 0, 'max': 0, 'mean': 0, 'median': 0}

        sorted_values = sorted(values)
        n = len(sorted_values)

        return {
            'min': min(values),
            'max': max(values),
            'mean': round(sum(values) / n, 2),
            'median': sorted_values[n // 2] if n % 2 == 1 else (sorted_values[n // 2 - 1] + sorted_values[n // 2]) / 2,
        }

    def _calculate_quality_score(self, flesch_ease: float, grade_level: float,
                                 avg_sentence_length: float, avg_word_length: float,
                                 vocabulary_diversity: float, standard: str) -> int:
        """Calculate overall quality score (0-100) based on multiple metrics."""
        standards = self.quality_standards.get(standard, self.quality_standards['general'])
        score = 0
        max_score = 100

        # Flesch Reading Ease (20 points)
        flesch_optimal = standards['flesch_ease']['optimal']
        flesch_range = 20
        flesch_diff = abs(flesch_ease - flesch_optimal)
        score += max(0, 20 - (flesch_diff / flesch_range * 20))

        # Grade Level (20 points)
        grade_optimal = standards['grade_level']['optimal']
        grade_range = 4
        grade_diff = abs(grade_level - grade_optimal)
        score += max(0, 20 - (grade_diff / grade_range * 20))

        # Sentence Length (20 points)
        sentence_optimal = standards['sentence_length']['optimal']
        sentence_range = 5
        sentence_diff = abs(avg_sentence_length - sentence_optimal)
        score += max(0, 20 - (sentence_diff / sentence_range * 20))

        # Word Length (20 points)
        word_optimal = standards['word_length']['optimal']
        word_range = 2
        word_diff = abs(avg_word_length - word_optimal)
        score += max(0, 20 - (word_diff / word_range * 20))

        # Vocabulary Diversity (20 points)
        vocab_optimal = standards['vocabulary_diversity']['optimal']
        vocab_range = 0.2
        vocab_diff = abs(vocabulary_diversity - vocab_optimal)
        score += max(0, 20 - (vocab_diff / vocab_range * 20))

        return int(min(max_score, max(0, score)))

    def _get_quality_rating(self, score: int) -> str:
        """Get quality rating from score."""
        if score >= 90:
            return "Excellent"
        elif score >= 80:
            return "Very Good"
        elif score >= 70:
            return "Good"
        elif score >= 60:
            return "Fair"
        elif score >= 50:
            return "Below Average"
        else:
            return "Needs Improvement"

    def _get_quality_recommendations(self, flesch_ease: float, grade_level: float,
                                     avg_sentence_length: float, avg_word_length: float,
                                     vocabulary_diversity: float, standard: str) -> List[str]:
        """Generate recommendations for improving text quality."""
        recommendations = []
        standards = self.quality_standards.get(standard, self.quality_standards['general'])

        # Check Flesch Reading Ease
        flesch_optimal = standards['flesch_ease']['optimal']
        if flesch_ease < flesch_optimal - 10:
            recommendations.append(
                "Text is too difficult to read. Use shorter sentences and simpler words."
            )
        elif flesch_ease > flesch_optimal + 10:
            recommendations.append(
                "Text might be too simple. Consider using more sophisticated vocabulary."
            )

        # Check Grade Level
        grade_optimal = standards['grade_level']['optimal']
        if grade_level > grade_optimal + 2:
            recommendations.append(
                f"Grade level is too high ({grade_level:.1f}). Target is around {grade_optimal}."
            )
        elif grade_level < grade_optimal - 2:
            recommendations.append(
                f"Grade level is too low ({grade_level:.1f}). Consider more complex sentence structures."
            )

        # Check Sentence Length
        sentence_optimal = standards['sentence_length']['optimal']
        if avg_sentence_length > sentence_optimal + 5:
            recommendations.append(
                f"Sentences are too long (avg: {avg_sentence_length:.1f} words). Break into shorter sentences."
            )
        elif avg_sentence_length < sentence_optimal - 5:
            recommendations.append(
                f"Sentences are too short (avg: {avg_sentence_length:.1f} words). Combine some sentences for better flow."
            )

        # Check Vocabulary Diversity
        vocab_optimal = standards['vocabulary_diversity']['optimal']
        if vocabulary_diversity < vocab_optimal - 0.1:
            recommendations.append(
                f"Low vocabulary diversity ({vocabulary_diversity:.2f}). Use more varied word choices."
            )
        elif vocabulary_diversity > vocab_optimal + 0.1:
            recommendations.append(
                f"Very high vocabulary diversity ({vocabulary_diversity:.2f}). Good variety!"
            )

        if not recommendations:
            recommendations.append("Text quality is within optimal range. No major improvements needed.")

        return recommendations

    def compare_to_standard(self, text: str, standard: str) -> Dict[str, Any]:
        """Compare text metrics to a specific standard."""
        analysis = self.analyze(text, standard)
        standards = self.quality_standards.get(standard, self.quality_standards['general'])

        comparisons = {}

        # Compare each metric
        flesch_ease = analysis['readability']['flesch_reading_ease']
        comparisons['flesch_ease'] = {
            'current': flesch_ease,
            'optimal': standards['flesch_ease']['optimal'],
            'min': standards['flesch_ease']['min'],
            'max': standards['flesch_ease']['max'],
            'status': self._get_metric_status(
                flesch_ease,
                standards['flesch_ease']['min'],
                standards['flesch_ease']['max']
            )
        }

        grade_level = analysis['readability']['flesch_kincaid_grade']
        comparisons['grade_level'] = {
            'current': grade_level,
            'optimal': standards['grade_level']['optimal'],
            'min': standards['grade_level']['min'],
            'max': standards['grade_level']['max'],
            'status': self._get_metric_status(
                grade_level,
                standards['grade_level']['min'],
                standards['grade_level']['max']
            )
        }

        return {
            'analysis': analysis,
            'standard': standard,
            'comparisons': comparisons,
            'overall_fit': self._calculate_overall_fit(comparisons)
        }

    def _get_metric_status(self, value: float, min_val: float, max_val: float) -> str:
        """Determine if metric is within acceptable range."""
        if min_val <= value <= max_val:
            return "✓ Within range"
        elif value < min_val:
            return "↓ Below range"
        else:
            return "↑ Above range"

    def _calculate_overall_fit(self, comparisons: Dict) -> int:
        """Calculate how well text fits the standard (0-100)."""
        total_score = 0
        count = 0

        for metric, data in comparisons.items():
            current = data['current']
            min_val = data['min']
            max_val = data['max']
            optimal = data['optimal']

            if min_val <= current <= max_val:
                # Within range, calculate distance from optimal
                range_size = max_val - min_val
                distance = abs(current - optimal)
                metric_score = max(0, 100 - (distance / range_size * 50))
            else:
                # Outside range
                if current < min_val:
                    distance = min_val - current
                else:
                    distance = current - max_val
                range_size = max_val - min_val
                metric_score = max(0, 50 - (distance / range_size * 50))

            total_score += metric_score
            count += 1

        return int(total_score / count) if count > 0 else 0
