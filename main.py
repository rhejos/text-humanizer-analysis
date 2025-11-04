#!/usr/bin/env python3
"""
Text Analysis and AI Humanization Tool - Main Application

A comprehensive tool for text analysis, bias detection, AI humanization,
and job-specific document optimization.

Usage:
    python main.py                    # Interactive mode
    python main.py --mode quick       # Quick analysis mode
    python main.py --mode guided      # Guided optimization mode
    python main.py --mode expert      # Expert command-line mode
    python main.py --file input.txt   # Analyze file
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from bias_detector import BiasDetector
from ai_humanizer import AIHumanizer
from text_analyzer import TextAnalyzer
from format_comparator import FormatComparator
from job_optimizer import JobOptimizer
from clarification_engine import ClarificationEngine
from seniority_adjuster import SeniorityAdjuster

from typing import Dict, List, Any, Optional
import argparse


class TextProcessingApp:
    """Main application orchestrator for text processing."""

    def __init__(self):
        """Initialize all processing modules."""
        self.bias_detector = BiasDetector()
        self.ai_humanizer = AIHumanizer()
        self.text_analyzer = TextAnalyzer()
        self.format_comparator = FormatComparator()
        self.job_optimizer = JobOptimizer()
        self.clarification_engine = ClarificationEngine()
        self.seniority_adjuster = SeniorityAdjuster()

    def quick_analysis_mode(self, text: str) -> Dict[str, Any]:
        """
        Quick analysis mode - instant analysis across all formats.

        Args:
            text: The text to analyze

        Returns:
            Comprehensive analysis results
        """
        print("\n" + "=" * 80)
        print("QUICK ANALYSIS MODE")
        print("=" * 80)

        results = {}

        # 1. Format Comparison
        print("\n[1/5] Analyzing format compatibility...")
        format_results = self.format_comparator.compare_all_formats(text)
        results['format_comparison'] = format_results

        # 2. Text Quality Analysis
        print("[2/5] Analyzing text quality...")
        quality_results = self.text_analyzer.analyze(text)
        results['text_quality'] = quality_results

        # 3. Bias Detection
        print("[3/5] Detecting bias...")
        bias_results = self.bias_detector.analyze(text)
        results['bias_detection'] = bias_results

        # 4. AI Humanization Analysis
        print("[4/5] Analyzing AI probability...")
        ai_results = self.ai_humanizer.humanize(text, aggressiveness='light')
        results['ai_analysis'] = ai_results

        # 5. Clarification Questions
        print("[5/5] Generating clarification questions...")
        clarification_results = self.clarification_engine.generate_questions(text)
        results['clarifications'] = clarification_results

        # Display results
        self._display_quick_analysis_results(results)

        return results

    def guided_optimization_mode(self, text: str) -> Dict[str, Any]:
        """
        Guided optimization mode - step-by-step with user input.

        Args:
            text: The text to optimize

        Returns:
            Optimized text and analysis
        """
        print("\n" + "=" * 80)
        print("GUIDED OPTIMIZATION MODE")
        print("=" * 80)

        results = {'original_text': text}

        # Step 1: Format detection and selection
        print("\n[STEP 1] Analyzing document format...")
        format_results = self.format_comparator.compare_all_formats(text)

        print(f"\nBest match: {format_results['best_match']['format_name']} "
              f"({format_results['best_match']['compatibility_score']}% compatible)")

        print("\nAvailable formats:")
        for i, (fmt_id, data) in enumerate(sorted(
            format_results['all_scores'].items(),
            key=lambda x: x[1]['compatibility_score'],
            reverse=True
        )[:5], 1):
            fmt_name = self.format_comparator.format_standards[fmt_id]['name']
            score = data['compatibility_score']
            print(f"  {i}. {fmt_name}: {score}%")

        # Get user selection
        target_format = self._get_user_input(
            "\nSelect target format (press Enter for best match): ",
            default=format_results['best_match']['format_id']
        )

        results['target_format'] = target_format

        # Step 2: Job selection (if resume or cover letter)
        target_job = None
        if target_format in ['resume', 'cover_letter']:
            print("\n[STEP 2] Select target job...")
            print("\nAvailable industries:")
            industries = self.job_optimizer.get_industries()
            for i, industry in enumerate(industries, 1):
                print(f"  {i}. {industry}")

            industry_choice = self._get_user_input(
                "\nSelect industry number (or press Enter to skip): ",
                default=None
            )

            if industry_choice:
                try:
                    selected_industry = industries[int(industry_choice) - 1]
                    jobs = self.job_optimizer.get_job_list(selected_industry)

                    print(f"\nAvailable jobs in {selected_industry}:")
                    for i, job in enumerate(jobs, 1):
                        print(f"  {i}. {job}")

                    job_choice = self._get_user_input("\nSelect job number: ")
                    if job_choice:
                        target_job = jobs[int(job_choice) - 1]
                except (ValueError, IndexError):
                    print("Invalid selection. Skipping job optimization.")

        results['target_job'] = target_job

        # Step 3: Seniority level (if job selected)
        seniority_level = None
        if target_job:
            print("\n[STEP 3] Select seniority level...")
            levels = ['entry', 'mid', 'senior', 'lead', 'director', 'executive']
            for i, level in enumerate(levels, 1):
                level_name = self.seniority_adjuster.seniority_levels[level]['name']
                print(f"  {i}. {level_name}")

            level_choice = self._get_user_input("\nSelect seniority level: ", default="2")
            if level_choice:
                try:
                    seniority_level = levels[int(level_choice) - 1]
                except (ValueError, IndexError):
                    seniority_level = 'mid'

        results['seniority_level'] = seniority_level

        # Step 4: Clarification questions
        print("\n[STEP 4] Identifying missing information...")
        clarifications = self.clarification_engine.generate_questions(
            text, document_type=target_format, job_title=target_job
        )

        if clarifications['total_questions'] > 0:
            print(f"\nFound {clarifications['total_questions']} clarification questions.")
            print("\nTop priority questions:")

            for i, q in enumerate(clarifications['questions'][:5], 1):
                priority = q['priority']
                symbol = '!' if priority == 'high' else '?' if priority == 'medium' else '·'
                print(f"  {symbol} {q['question']}")

            answer_questions = self._get_user_input(
                "\nWould you like to answer these questions? (y/n): ",
                default='n'
            ).lower()

            if answer_questions == 'y':
                # This would be implemented in a full interactive session
                print("\n(In full implementation, user would answer questions here)")

        # Step 5: Run all analyses
        print("\n[STEP 5] Running comprehensive analysis...")

        # Bias detection
        bias_results = self.bias_detector.analyze(text)
        results['bias'] = bias_results

        # AI humanization
        ai_results = self.ai_humanizer.humanize(text, aggressiveness='medium')
        results['ai_humanization'] = ai_results

        # Text quality
        quality_results = self.text_analyzer.analyze(text)
        results['quality'] = quality_results

        # Job optimization
        if target_job:
            job_results = self.job_optimizer.analyze_for_job(text, target_job)
            results['job_optimization'] = job_results

        # Seniority adjustment
        if seniority_level:
            seniority_results = self.seniority_adjuster.analyze_seniority_fit(text, seniority_level)
            results['seniority'] = seniority_results

        # Display results
        self._display_guided_results(results)

        return results

    def expert_mode(self, text: str, **options) -> Dict[str, Any]:
        """
        Expert mode - full command-line control with all options.

        Args:
            text: The text to process
            **options: All processing options

        Returns:
            Complete analysis results
        """
        results = {}

        # Run all analyses based on options
        if options.get('analyze_bias', True):
            results['bias'] = self.bias_detector.analyze(text)

        if options.get('humanize', True):
            aggressiveness = options.get('humanize_aggressiveness', 'medium')
            results['ai_humanization'] = self.ai_humanizer.humanize(text, aggressiveness)

        if options.get('analyze_quality', True):
            standard = options.get('quality_standard', 'general')
            results['quality'] = self.text_analyzer.analyze(text, standard)

        if options.get('compare_formats', True):
            results['formats'] = self.format_comparator.compare_all_formats(text)

        if options.get('job_title'):
            results['job_optimization'] = self.job_optimizer.analyze_for_job(
                text, options['job_title'], options.get('job_description')
            )

        if options.get('seniority_level'):
            results['seniority'] = self.seniority_adjuster.analyze_seniority_fit(
                text, options['seniority_level']
            )

        if options.get('generate_questions', True):
            results['clarifications'] = self.clarification_engine.generate_questions(
                text, document_type=options.get('document_type', 'resume')
            )

        return results

    def _display_quick_analysis_results(self, results: Dict[str, Any]) -> None:
        """Display quick analysis results in a formatted way."""
        print("\n" + "=" * 80)
        print("COMPREHENSIVE TEXT ANALYSIS REPORT")
        print("=" * 80)

        # Format Comparison
        format_comp = results['format_comparison']
        print("\n📄 FORMAT COMPARISON (All Formats Analyzed):")
        print("-" * 80)

        best_match = format_comp['best_match']
        print(f"Current Best Match: {best_match['format_name']} "
              f"({best_match['compatibility_score']}% compatible)")

        print("\nFormat Compatibility Scores:")
        for fmt_id, data in sorted(
            format_comp['all_scores'].items(),
            key=lambda x: x[1]['compatibility_score'],
            reverse=True
        ):
            fmt_name = self.format_comparator.format_standards[fmt_id]['name']
            score = data['compatibility_score']
            indicator = '✓' if fmt_id == best_match['format_id'] else '○'
            print(f"  {indicator} {fmt_name:30s} {score:3d}/100")

        # Text Quality
        quality = results['text_quality']
        print("\n📊 TEXT QUALITY ANALYSIS:")
        print("-" * 80)
        print(f"Quality Score:        {quality['quality']['overall_score']}/100 "
              f"({quality['quality']['rating']})")
        print(f"Word Count:           {quality['basic_stats']['word_count']}")
        print(f"Reading Ease:         {quality['readability']['flesch_reading_ease']:.1f}/100 "
              f"({quality['readability']['readability_level']})")
        print(f"Grade Level:          {quality['readability']['flesch_kincaid_grade']:.1f} "
              f"({quality['readability']['grade_interpretation']})")
        print(f"Vocabulary Diversity: {quality['averages']['vocabulary_diversity']:.2f}")

        # Bias Detection
        bias = results['bias_detection']
        print("\n⚖️  BIAS DETECTION:")
        print("-" * 80)
        print(f"Overall Bias Score:   {bias['overall_bias_score']}/100 "
              f"({bias['severity'].upper()})")
        print(f"Inclusivity Score:    {bias['inclusivity_score']}/100")
        print(f"Total Issues:         {bias['total_issues']}")

        print("\nBreakdown by Type:")
        for bias_type, data in bias['bias_types'].items():
            indicator = '✗' if data['count'] > 0 else '✓'
            print(f"  {indicator} {bias_type.capitalize():15s} {data['count']} issues")

        # AI Analysis
        ai = results['ai_analysis']
        print("\n🤖 AI TEXT ANALYSIS:")
        print("-" * 80)
        print(f"AI Probability:       {ai['ai_probability_before']}/100")

        if ai['ai_probability_before'] < 20:
            print("Assessment:           ✓ Very human-like")
        elif ai['ai_probability_before'] < 40:
            print("Assessment:           ✓ Mostly human-like")
        elif ai['ai_probability_before'] < 60:
            print("Assessment:           ○ Somewhat human-like")
        else:
            print("Assessment:           ✗ Likely AI-generated")

        # Clarifications
        clarifications = results['clarifications']
        print("\n❓ CLARIFICATION QUESTIONS:")
        print("-" * 80)
        print(f"Completeness Score:   {clarifications['completeness_score']}/100")
        print(f"Questions Generated:  {clarifications['total_questions']}")

        if clarifications['total_questions'] > 0:
            print("\nTop Priority Questions:")
            for i, q in enumerate(clarifications['questions'][:5], 1):
                priority_symbol = '🔴' if q['priority'] == 'high' else '🟡' if q['priority'] == 'medium' else '🟢'
                print(f"  {i}. {priority_symbol} {q['question']}")

        print("\n" + "=" * 80)

    def _display_guided_results(self, results: Dict[str, Any]) -> None:
        """Display guided optimization results."""
        print("\n" + "=" * 80)
        print("OPTIMIZATION RESULTS")
        print("=" * 80)

        print(f"\nTarget Format:     {results.get('target_format', 'N/A')}")
        print(f"Target Job:        {results.get('target_job', 'N/A')}")
        print(f"Seniority Level:   {results.get('seniority_level', 'N/A')}")

        # Summary scores
        print("\n📈 SUMMARY SCORES:")
        print("-" * 80)

        if 'quality' in results:
            print(f"Text Quality:      {results['quality']['quality']['overall_score']}/100")

        if 'bias' in results:
            print(f"Inclusivity:       {results['bias']['inclusivity_score']}/100")

        if 'ai_humanization' in results:
            print(f"Human-likeness:    {100 - results['ai_humanization']['ai_probability_after']}/100")

        if 'job_optimization' in results:
            print(f"Job Match:         {results['job_optimization']['overall_match']}/100")

        if 'seniority' in results:
            print(f"Seniority Fit:     {results['seniority']['overall_fit_score']}/100")

        print("\n" + "=" * 80)

    def _get_user_input(self, prompt: str, default: Optional[str] = None) -> str:
        """Get user input with optional default value."""
        if default:
            prompt = f"{prompt}[{default}] "
        try:
            response = input(prompt).strip()
            return response if response else default
        except (EOFError, KeyboardInterrupt):
            return default if default else ""

    def export_results(self, results: Dict[str, Any], format: str = 'text') -> str:
        """
        Export results in specified format.

        Args:
            results: Analysis results
            format: Export format ('text', 'markdown', 'html')

        Returns:
            Formatted export string
        """
        if format == 'markdown':
            return self._export_markdown(results)
        elif format == 'html':
            return self._export_html(results)
        else:
            return self._export_text(results)

    def _export_text(self, results: Dict[str, Any]) -> str:
        """Export results as plain text."""
        output = []
        output.append("=" * 80)
        output.append("TEXT ANALYSIS REPORT")
        output.append("=" * 80)
        output.append("")

        # Add all results
        for key, data in results.items():
            output.append(f"{key.upper().replace('_', ' ')}:")
            output.append("-" * 80)
            output.append(str(data))
            output.append("")

        return "\n".join(output)

    def _export_markdown(self, results: Dict[str, Any]) -> str:
        """Export results as markdown."""
        output = []
        output.append("# Text Analysis Report")
        output.append("")

        for key, data in results.items():
            output.append(f"## {key.replace('_', ' ').title()}")
            output.append("")
            output.append(f"```\n{data}\n```")
            output.append("")

        return "\n".join(output)

    def _export_html(self, results: Dict[str, Any]) -> str:
        """Export results as HTML."""
        output = []
        output.append("<!DOCTYPE html>")
        output.append("<html><head><title>Text Analysis Report</title></head><body>")
        output.append("<h1>Text Analysis Report</h1>")

        for key, data in results.items():
            output.append(f"<h2>{key.replace('_', ' ').title()}</h2>")
            output.append(f"<pre>{data}</pre>")

        output.append("</body></html>")
        return "\n".join(output)


def main():
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(
        description='Text Analysis and AI Humanization Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                          # Interactive mode
  python main.py --mode quick             # Quick analysis
  python main.py --mode guided            # Guided optimization
  python main.py --file resume.txt        # Analyze file
  python main.py --text "Your text here"  # Analyze text
        """
    )

    parser.add_argument('--mode', choices=['quick', 'guided', 'expert'],
                       default='quick',
                       help='Operating mode (default: quick)')
    parser.add_argument('--file', help='Input file path')
    parser.add_argument('--text', help='Input text directly')
    parser.add_argument('--output', help='Output file path')
    parser.add_argument('--format', choices=['text', 'markdown', 'html'],
                       default='text',
                       help='Output format (default: text)')

    args = parser.parse_args()

    # Initialize app
    app = TextProcessingApp()

    # Get input text
    text = None
    if args.text:
        text = args.text
    elif args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception as e:
            print(f"Error reading file: {e}")
            sys.exit(1)
    else:
        # Interactive text input
        print("Enter or paste your text (press Ctrl+D or Ctrl+Z when done):")
        print("-" * 80)
        try:
            text = sys.stdin.read()
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            sys.exit(0)

    if not text or not text.strip():
        print("Error: No text provided.")
        sys.exit(1)

    # Process based on mode
    if args.mode == 'quick':
        results = app.quick_analysis_mode(text)
    elif args.mode == 'guided':
        results = app.guided_optimization_mode(text)
    else:
        results = app.expert_mode(text)

    # Export results if requested
    if args.output:
        export_text = app.export_results(results, args.format)
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(export_text)
            print(f"\nResults exported to: {args.output}")
        except Exception as e:
            print(f"Error writing output file: {e}")


if __name__ == '__main__':
    main()
