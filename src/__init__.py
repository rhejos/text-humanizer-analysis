"""
Text Analysis and AI Humanization Tool

A comprehensive Python tool for text analysis, bias detection, AI humanization,
and job-specific document optimization.
"""

__version__ = "1.0.0"
__author__ = "Text Humanizer Analysis Team"

from .bias_detector import BiasDetector
from .ai_humanizer import AIHumanizer
from .text_analyzer import TextAnalyzer
from .format_comparator import FormatComparator
from .job_optimizer import JobOptimizer
from .clarification_engine import ClarificationEngine
from .seniority_adjuster import SeniorityAdjuster

__all__ = [
    'BiasDetector',
    'AIHumanizer',
    'TextAnalyzer',
    'FormatComparator',
    'JobOptimizer',
    'ClarificationEngine',
    'SeniorityAdjuster',
]
