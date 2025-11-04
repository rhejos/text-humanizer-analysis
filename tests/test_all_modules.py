"""
Comprehensive Test Suite for Text Analysis and AI Humanization Tool

Tests all modules and their integration.
"""

import sys
import os
import unittest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from bias_detector import BiasDetector
from ai_humanizer import AIHumanizer
from text_analyzer import TextAnalyzer
from format_comparator import FormatComparator
from job_optimizer import JobOptimizer
from clarification_engine import ClarificationEngine
from seniority_adjuster import SeniorityAdjuster


class TestBiasDetector(unittest.TestCase):
    """Test bias detection functionality."""

    def setUp(self):
        """Set up test instance."""
        self.detector = BiasDetector()

    def test_gender_bias_detection(self):
        """Test detection of gender bias."""
        text = "The chairman and his manpower team need a strong policeman."
        result = self.detector.analyze(text)

        self.assertGreater(result['bias_types']['gender']['count'], 0)
        self.assertGreater(result['overall_bias_score'], 0)

    def test_no_bias_text(self):
        """Test text without bias."""
        text = "The team worked together to complete the project successfully."
        result = self.detector.analyze(text)

        self.assertLess(result['overall_bias_score'], 20)
        self.assertGreater(result['inclusivity_score'], 80)

    def test_racial_bias_detection(self):
        """Test detection of racial bias."""
        text = "We need to blacklist those items from the master list."
        result = self.detector.analyze(text)

        self.assertGreater(result['bias_types']['racial']['count'], 0)

    def test_ableist_language_detection(self):
        """Test detection of ableist language."""
        text = "That idea is crazy and the plan is lame."
        result = self.detector.analyze(text)

        self.assertGreater(result['bias_types']['ability']['count'], 0)


class TestAIHumanizer(unittest.TestCase):
    """Test AI humanization functionality."""

    def setUp(self):
        """Set up test instance."""
        self.humanizer = AIHumanizer()

    def test_ai_phrase_removal(self):
        """Test removal of AI phrases."""
        text = "As an AI language model, I believe it's important to note that this is correct."
        result = self.humanizer.humanize(text)

        self.assertNotIn("as an ai language model", result['humanized_text'].lower())
        self.assertNotIn("it's important to note", result['humanized_text'].lower())
        self.assertGreater(result['total_changes'], 0)

    def test_contraction_addition(self):
        """Test addition of contractions."""
        text = "I do not think that is correct. We should not do that."
        result = self.humanizer.humanize(text, aggressiveness='medium')

        self.assertIn("don't", result['humanized_text'].lower())
        self.assertIn("shouldn't", result['humanized_text'].lower())

    def test_ai_probability_calculation(self):
        """Test AI probability scoring."""
        ai_text = "As an AI language model, it's important to note that furthermore, moreover, and additionally, one must consider various factors."
        human_text = "I think we should consider a few things here. First, there's the cost. Second, there's timing."

        ai_result = self.humanizer.humanize(ai_text)
        human_result = self.humanizer.humanize(human_text)

        self.assertGreater(ai_result['ai_probability_before'], human_result['ai_probability_before'])


class TestTextAnalyzer(unittest.TestCase):
    """Test text analysis functionality."""

    def setUp(self):
        """Set up test instance."""
        self.analyzer = TextAnalyzer()

    def test_basic_stats(self):
        """Test basic text statistics."""
        text = "This is a test. This is only a test."
        result = self.analyzer.analyze(text)

        self.assertEqual(result['basic_stats']['word_count'], 9)
        self.assertEqual(result['basic_stats']['sentence_count'], 2)

    def test_readability_scores(self):
        """Test readability scoring."""
        simple_text = "The cat sat on the mat. The dog ran fast."
        result = self.analyzer.analyze(simple_text)

        self.assertIn('flesch_reading_ease', result['readability'])
        self.assertIn('flesch_kincaid_grade', result['readability'])
        self.assertGreater(result['readability']['flesch_reading_ease'], 60)

    def test_vocabulary_diversity(self):
        """Test vocabulary diversity calculation."""
        diverse_text = "The quick brown fox jumps over the lazy dog."
        repetitive_text = "The the the the the the the the the."

        diverse_result = self.analyzer.analyze(diverse_text)
        repetitive_result = self.analyzer.analyze(repetitive_text)

        self.assertGreater(
            diverse_result['averages']['vocabulary_diversity'],
            repetitive_result['averages']['vocabulary_diversity']
        )

    def test_quality_score(self):
        """Test quality score calculation."""
        text = "This is a well-written text. It has good structure. The sentences are clear."
        result = self.analyzer.analyze(text)

        self.assertIn('quality', result)
        self.assertGreater(result['quality']['overall_score'], 0)
        self.assertLessEqual(result['quality']['overall_score'], 100)


class TestFormatComparator(unittest.TestCase):
    """Test format comparison functionality."""

    def setUp(self):
        """Set up test instance."""
        self.comparator = FormatComparator()

    def test_resume_detection(self):
        """Test resume format detection."""
        resume_text = """
        John Doe
        john@email.com | (555) 123-4567

        EXPERIENCE
        Software Engineer at Tech Corp (Jan 2020 - Present)
        • Developed features using Python and JavaScript
        • Improved performance by 25%
        • Led team of 5 developers

        EDUCATION
        BS Computer Science, University (2019)
        GPA: 3.8

        SKILLS
        Python, JavaScript, SQL, Git
        """

        result = self.comparator.compare_all_formats(resume_text)

        # Should identify as resume-like (top 2 match)
        self.assertIn(result['best_match']['format_id'], ['resume', 'email', 'linkedin_post'])
        self.assertGreater(result['best_match']['compatibility_score'], 30)

    def test_cover_letter_detection(self):
        """Test cover letter format detection."""
        cover_letter = """
        Dear Hiring Manager,

        I am writing to express my interest in the Software Engineer position at your company.
        I have 5 years of experience in software development and believe I would be a great fit.

        In my current role, I have successfully led multiple projects and improved system performance.
        I am excited about the opportunity to bring my skills to your team.

        Thank you for your consideration.

        Sincerely,
        John Doe
        """

        result = self.comparator.compare_all_formats(cover_letter)

        # Should score high for cover letter
        self.assertIn('cover_letter', result['all_scores'])
        self.assertGreater(result['all_scores']['cover_letter']['compatibility_score'], 40)


class TestJobOptimizer(unittest.TestCase):
    """Test job optimization functionality."""

    def setUp(self):
        """Set up test instance."""
        self.optimizer = JobOptimizer()

    def test_job_database_exists(self):
        """Test that job database is populated."""
        self.assertGreater(len(self.optimizer.jobs_database), 0)
        self.assertIn('Software Engineer', self.optimizer.jobs_database)

    def test_get_industries(self):
        """Test getting list of industries."""
        industries = self.optimizer.get_industries()

        self.assertGreater(len(industries), 0)
        self.assertIn('Technology', industries)

    def test_get_job_list(self):
        """Test getting jobs by industry."""
        tech_jobs = self.optimizer.get_job_list('Technology')

        self.assertGreater(len(tech_jobs), 0)
        self.assertIn('Software Engineer', tech_jobs)

    def test_job_analysis(self):
        """Test job-specific analysis."""
        resume_text = """
        Software Engineer with 5 years experience in Python, JavaScript, and React.
        Built scalable web applications. Improved system performance by 30%.
        Led team of 3 developers. Expert in AWS and Docker.
        """

        result = self.optimizer.analyze_for_job(resume_text, 'Software Engineer')

        self.assertIn('overall_match', result)
        self.assertIn('keywords_match', result)
        self.assertIn('skills_match', result)
        self.assertGreater(result['overall_match'], 0)

    def test_keyword_matching(self):
        """Test keyword matching."""
        text_with_keywords = "Experienced in Python, Java, AWS, Docker, and Agile development."
        text_without_keywords = "I am a developer who writes code."

        result_with = self.optimizer.analyze_for_job(text_with_keywords, 'Software Engineer')
        result_without = self.optimizer.analyze_for_job(text_without_keywords, 'Software Engineer')

        self.assertGreater(
            result_with['keywords_match']['percentage'],
            result_without['keywords_match']['percentage']
        )


class TestClarificationEngine(unittest.TestCase):
    """Test clarification question generation."""

    def setUp(self):
        """Set up test instance."""
        self.engine = ClarificationEngine()

    def test_question_generation(self):
        """Test generating questions for incomplete text."""
        incomplete_text = "I improved performance. I managed a team."

        result = self.engine.generate_questions(incomplete_text, 'resume')

        self.assertGreater(result['total_questions'], 0)
        self.assertIn('questions', result)

    def test_completeness_score(self):
        """Test completeness scoring."""
        complete_text = """
        John Doe | john@email.com | (555) 123-4567

        Software Engineer at Tech Corp (Jan 2020 - Dec 2022, San Francisco, CA)
        - Improved system performance by 30% using Python and React
        - Led team of 5 developers
        - Reduced costs by $50,000 annually

        Education: BS Computer Science, Stanford University (2019), GPA: 3.8
        """

        incomplete_text = "I worked at a company and did some things."

        complete_result = self.engine.generate_questions(complete_text, 'resume')
        incomplete_result = self.engine.generate_questions(incomplete_text, 'resume')

        self.assertGreater(
            complete_result['completeness_score'],
            incomplete_result['completeness_score']
        )


class TestSeniorityAdjuster(unittest.TestCase):
    """Test seniority level adjustment."""

    def setUp(self):
        """Set up test instance."""
        self.adjuster = SeniorityAdjuster()

    def test_seniority_levels_exist(self):
        """Test that all seniority levels are defined."""
        levels = ['entry', 'mid', 'senior', 'lead', 'director', 'executive']

        for level in levels:
            self.assertIn(level, self.adjuster.seniority_levels)

    def test_entry_level_analysis(self):
        """Test entry level fit analysis."""
        entry_text = """
        Recent graduate with BS in Computer Science. Completed coursework in algorithms
        and data structures. Built several projects including a web application.
        Eager to learn and contribute to a development team.
        """

        result = self.adjuster.analyze_seniority_fit(entry_text, 'entry')

        self.assertGreater(result['overall_fit_score'], 20)

    def test_senior_level_analysis(self):
        """Test senior level fit analysis."""
        senior_text = """
        Senior Software Engineer with 8 years of experience. Architected and led
        development of microservices platform serving 1M+ users. Mentored team of
        10 engineers. Drove technical strategy and made critical architecture decisions.
        """

        result = self.adjuster.analyze_seniority_fit(senior_text, 'senior')

        self.assertGreater(result['overall_fit_score'], 30)

    def test_seniority_mismatch_detection(self):
        """Test detection of seniority level mismatch."""
        entry_text = "Recent graduate eager to learn. Completed coursework."
        senior_text = "Architected enterprise systems. Led teams. 10 years experience."

        entry_to_senior = self.adjuster.analyze_seniority_fit(entry_text, 'senior')
        senior_to_entry = self.adjuster.analyze_seniority_fit(senior_text, 'entry')

        # Both should show lower fit scores due to mismatch
        self.assertLess(entry_to_senior['overall_fit_score'], 70)
        self.assertLess(senior_to_entry['overall_fit_score'], 70)


class TestIntegration(unittest.TestCase):
    """Test integration of multiple modules."""

    def test_full_resume_analysis(self):
        """Test complete resume analysis using all modules."""
        resume_text = """
        John Doe
        john@email.com | (555) 123-4567

        EXPERIENCE
        Software Engineer at Tech Corp (Jan 2020 - Present)
        • Developed scalable web applications using Python and React
        • Improved system performance by 30%
        • Led team of 5 developers

        EDUCATION
        BS Computer Science, MIT (2019)
        GPA: 3.8

        SKILLS
        Python, JavaScript, React, AWS, Docker, Git
        """

        # Test all modules
        bias_detector = BiasDetector()
        ai_humanizer = AIHumanizer()
        text_analyzer = TextAnalyzer()
        format_comparator = FormatComparator()
        job_optimizer = JobOptimizer()

        # Run analyses
        bias_result = bias_detector.analyze(resume_text)
        ai_result = ai_humanizer.humanize(resume_text)
        quality_result = text_analyzer.analyze(resume_text)
        format_result = format_comparator.compare_all_formats(resume_text)
        job_result = job_optimizer.analyze_for_job(resume_text, 'Software Engineer')

        # Verify all analyses completed successfully
        self.assertIn('overall_bias_score', bias_result)
        self.assertIn('ai_probability_before', ai_result)
        self.assertIn('quality', quality_result)
        self.assertIn('best_match', format_result)
        self.assertIn('overall_match', job_result)

        # Verify reasonable scores
        self.assertLessEqual(bias_result['overall_bias_score'], 100)
        self.assertLessEqual(ai_result['ai_probability_before'], 100)
        self.assertLessEqual(quality_result['quality']['overall_score'], 100)

    def test_performance(self):
        """Test that analysis completes in reasonable time."""
        import time

        # Create a moderately long text
        text = "This is a test sentence. " * 500  # ~2500 words

        detector = BiasDetector()
        analyzer = TextAnalyzer()

        start = time.time()
        detector.analyze(text)
        analyzer.analyze(text)
        end = time.time()

        # Should complete in under 2 seconds for 2500 words
        self.assertLess(end - start, 2.0)


def run_tests():
    """Run all tests."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestBiasDetector))
    suite.addTests(loader.loadTestsFromTestCase(TestAIHumanizer))
    suite.addTests(loader.loadTestsFromTestCase(TestTextAnalyzer))
    suite.addTests(loader.loadTestsFromTestCase(TestFormatComparator))
    suite.addTests(loader.loadTestsFromTestCase(TestJobOptimizer))
    suite.addTests(loader.loadTestsFromTestCase(TestClarificationEngine))
    suite.addTests(loader.loadTestsFromTestCase(TestSeniorityAdjuster))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
