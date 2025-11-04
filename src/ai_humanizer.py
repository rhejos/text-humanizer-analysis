"""
AI Text Humanization Module

Removes AI-typical phrases, symbols, and patterns to make text sound more natural
and human-like. Adds contractions, varies sentence structure, and reduces formality.
"""

import re
import random
from typing import Dict, List, Tuple, Any


class AIHumanizer:
    """Humanizes AI-generated text by removing typical AI patterns and markers."""

    def __init__(self):
        """Initialize humanization patterns and replacements."""
        self.ai_phrases = self._initialize_ai_phrases()
        self.ai_symbols = self._initialize_ai_symbols()
        self.contractions = self._initialize_contractions()
        self.formal_replacements = self._initialize_formal_replacements()
        self.sentence_starters = self._initialize_sentence_starters()

    def _initialize_ai_phrases(self) -> List[Tuple[str, str]]:
        """Initialize common AI phrases to remove or replace."""
        return [
            (r"(?i)\bas an ai language model,?\s*", ""),
            (r"(?i)\bi'm (just )?an ai(,| and)?\s*", ""),
            (r"(?i)\bi don't have personal (opinions|experiences|feelings)\s*,?\s*", ""),
            (r"(?i)\bit'?s important to note that\s*", ""),
            (r"(?i)\bit'?s worth noting that\s*", ""),
            (r"(?i)\bit'?s worth mentioning that\s*", ""),
            (r"(?i)\bin conclusion,?\s*", ""),
            (r"(?i)\bto summarize,?\s*", ""),
            (r"(?i)\bin summary,?\s*", ""),
            (r"(?i)\bcertainly,?\s*", ""),
            (r"(?i)\babsolutely,?\s*", ""),
            (r"(?i)\bof course,?\s*", ""),
            (r"(?i)\bindeed,?\s*", ""),
            (r"(?i)\bfurthermore,?\s*", "Additionally, "),
            (r"(?i)\bmoreover,?\s*", "Also, "),
            (r"(?i)\badditionally,?\s*", "Also, "),
            (r"(?i)\bhowever, it'?s important to\s*", "But "),
            (r"(?i)\bthat being said,?\s*", "But "),
            (r"(?i)\bon the other hand,?\s*", "However, "),
            (r"(?i)\bplease note that\s*", ""),
            (r"(?i)\bkindly note that\s*", ""),
            (r"(?i)\bi hope this helps\s*!?", ""),
            (r"(?i)\bfeel free to\s*", ""),
            (r"(?i)\bdon'?t hesitate to\s*", ""),
            (r"(?i)\bi understand your (concern|question|request)\s*,?\s*", ""),
            (r"(?i)\blet me (explain|clarify|elaborate)\s*:?\s*", ""),
            (r"(?i)\bhere'?s what you need to know\s*:?\s*", ""),
            (r"(?i)\bthe key (thing|point|factor) (is|to understand)\s*", ""),
            (r"(?i)\bit'?s crucial to understand that\s*", ""),
            (r"(?i)\bmultiple (factors|aspects|elements) (contribute to|affect)\s*", "Several things affect "),
            (r"(?i)\ba (wide|broad) (range|variety) of\s*", "many "),
            (r"(?i)\bnumerous (factors|aspects|elements)\s*", "many things "),
            (r"(?i)\bvarious (factors|aspects|elements)\s*", "different things "),
            (r"(?i)\bthere (is|are) several (ways|methods) to\s*", "You can "),
            (r"(?i)\bone of the (most )?(important|key|critical) (aspects|factors|points)\s*", "An important point "),
        ]

    def _initialize_ai_symbols(self) -> List[str]:
        """Initialize AI-typical symbols and special characters."""
        return [
            '●', '○', '◆', '◇', '■', '□', '▪', '▫', '※',
            '【', '】', '『', '』', '「', '」',
            '➤', '➢', '➣', '➔', '→', '⇒',
            '✓', '✔', '✗', '✘', '☐', '☑', '☒',
            '★', '☆', '♦', '◘', '◙',
        ]

    def _initialize_contractions(self) -> Dict[str, str]:
        """Initialize contractions for more natural language."""
        return {
            r'\bdo not\b': "don't",
            r'\bdoes not\b': "doesn't",
            r'\bdid not\b': "didn't",
            r'\bwill not\b': "won't",
            r'\bwould not\b': "wouldn't",
            r'\bshould not\b': "shouldn't",
            r'\bcould not\b': "couldn't",
            r'\bcannot\b': "can't",
            r'\bcan not\b': "can't",
            r'\bhave not\b': "haven't",
            r'\bhas not\b': "hasn't",
            r'\bhad not\b': "hadn't",
            r'\bare not\b': "aren't",
            r'\bis not\b': "isn't",
            r'\bwas not\b': "wasn't",
            r'\bwere not\b': "weren't",
            r'\bmight not\b': "mightn't",
            r'\bmust not\b': "mustn't",
            r'\bI am\b': "I'm",
            r'\byou are\b': "you're",
            r'\bhe is\b': "he's",
            r'\bshe is\b': "she's",
            r'\bit is\b': "it's",
            r'\bwe are\b': "we're",
            r'\bthey are\b': "they're",
            r'\bI will\b': "I'll",
            r'\byou will\b': "you'll",
            r'\bhe will\b': "he'll",
            r'\bshe will\b': "she'll",
            r'\bit will\b': "it'll",
            r'\bwe will\b': "we'll",
            r'\bthey will\b': "they'll",
            r'\bI would\b': "I'd",
            r'\byou would\b': "you'd",
            r'\bhe would\b': "he'd",
            r'\bshe would\b': "she'd",
            r'\bwe would\b': "we'd",
            r'\bthey would\b': "they'd",
            r'\bI have\b': "I've",
            r'\byou have\b': "you've",
            r'\bwe have\b': "we've",
            r'\bthey have\b': "they've",
            r'\bthat is\b': "that's",
            r'\bthere is\b': "there's",
            r'\bwhat is\b': "what's",
            r'\bwho is\b': "who's",
            r'\bwhere is\b': "where's",
            r'\bwhen is\b': "when's",
            r'\bwhy is\b': "why's",
            r'\bhow is\b': "how's",
        }

    def _initialize_formal_replacements(self) -> Dict[str, List[str]]:
        """Initialize formal words with conversational alternatives."""
        return {
            'utilize': ['use'],
            'facilitate': ['help', 'make easier'],
            'endeavor': ['try', 'attempt'],
            'ascertain': ['find out', 'determine'],
            'commence': ['start', 'begin'],
            'terminate': ['end', 'stop'],
            'purchase': ['buy'],
            'obtain': ['get'],
            'receive': ['get'],
            'regarding': ['about'],
            'concerning': ['about'],
            'therefore': ['so'],
            'thus': ['so'],
            'hence': ['so'],
            'consequently': ['as a result', 'so'],
            'nevertheless': ['but', 'still'],
            'nonetheless': ['but', 'still'],
            'substantial': ['large', 'big'],
            'numerous': ['many'],
            'sufficient': ['enough'],
            'approximately': ['about', 'around'],
            'demonstrate': ['show'],
            'indicate': ['show'],
            'implement': ['use', 'apply'],
            'acquire': ['get'],
            'accomplish': ['do', 'achieve'],
            'assist': ['help'],
            'construct': ['build'],
            'modify': ['change'],
            'optimize': ['improve'],
            'prioritize': ['focus on'],
            'subsequent': ['next', 'later'],
            'aforementioned': ['mentioned earlier'],
            'heretofore': ['until now'],
        }

    def _initialize_sentence_starters(self) -> Dict[str, List[str]]:
        """Initialize varied sentence starters."""
        return {
            'First,': ['First,', 'To start,', 'Initially,', 'First off,'],
            'Second,': ['Second,', 'Next,', 'Then,', 'After that,'],
            'Finally,': ['Finally,', 'Lastly,', 'In the end,', 'To wrap up,'],
            'For example,': ['For example,', 'For instance,', 'Like,', 'Say,'],
            'In other words,': ['In other words,', 'Put simply,', 'Basically,', 'Essentially,'],
        }

    def humanize(self, text: str, aggressiveness: str = 'medium') -> Dict[str, Any]:
        """
        Humanize AI-generated text.

        Args:
            text: The text to humanize
            aggressiveness: How aggressively to humanize ('light', 'medium', 'heavy')

        Returns:
            Dictionary containing humanized text and analysis
        """
        original_text = text
        changes_made = []

        # Calculate AI probability before humanization
        ai_score_before = self._calculate_ai_probability(text)

        # Step 1: Remove AI phrases
        text, phrase_changes = self._remove_ai_phrases(text)
        changes_made.extend(phrase_changes)

        # Step 2: Remove AI symbols
        text, symbol_changes = self._remove_ai_symbols(text)
        changes_made.extend(symbol_changes)

        # Step 3: Add contractions
        if aggressiveness in ['medium', 'heavy']:
            text, contraction_changes = self._add_contractions(text)
            changes_made.extend(contraction_changes)

        # Step 4: Replace formal words
        if aggressiveness in ['medium', 'heavy']:
            text, formal_changes = self._replace_formal_words(text)
            changes_made.extend(formal_changes)

        # Step 5: Vary sentence structure
        if aggressiveness == 'heavy':
            text, structure_changes = self._vary_sentence_structure(text)
            changes_made.extend(structure_changes)

        # Step 6: Reduce excessive politeness
        text, politeness_changes = self._reduce_politeness(text)
        changes_made.extend(politeness_changes)

        # Calculate AI probability after humanization
        ai_score_after = self._calculate_ai_probability(text)

        return {
            'original_text': original_text,
            'humanized_text': text,
            'ai_probability_before': ai_score_before,
            'ai_probability_after': ai_score_after,
            'improvement': ai_score_before - ai_score_after,
            'changes_made': changes_made,
            'total_changes': len(changes_made),
            'aggressiveness': aggressiveness
        }

    def _remove_ai_phrases(self, text: str) -> Tuple[str, List[str]]:
        """Remove common AI phrases."""
        changes = []
        for pattern, replacement in self.ai_phrases:
            matches = list(re.finditer(pattern, text))
            if matches:
                for match in matches:
                    changes.append(f"Removed AI phrase: '{match.group()}'")
                text = re.sub(pattern, replacement, text)
        return text, changes

    def _remove_ai_symbols(self, text: str) -> Tuple[str, List[str]]:
        """Remove AI-typical symbols."""
        changes = []
        for symbol in self.ai_symbols:
            if symbol in text:
                count = text.count(symbol)
                changes.append(f"Removed {count}x '{symbol}' symbol(s)")
                text = text.replace(symbol, '')
        return text, changes

    def _add_contractions(self, text: str) -> Tuple[str, List[str]]:
        """Add natural contractions."""
        changes = []
        for pattern, contraction in self.contractions.items():
            matches = list(re.finditer(pattern, text, re.IGNORECASE))
            if matches:
                # Preserve case for first letter
                for match in matches:
                    original = match.group()
                    if original[0].isupper():
                        replacement = contraction.capitalize()
                    else:
                        replacement = contraction
                    changes.append(f"Added contraction: '{original}' → '{replacement}'")
                    text = text[:match.start()] + replacement + text[match.end():]
        return text, changes

    def _replace_formal_words(self, text: str) -> Tuple[str, List[str]]:
        """Replace overly formal words with conversational alternatives."""
        changes = []
        for formal, alternatives in self.formal_replacements.items():
            pattern = r'\b' + formal + r'\b'
            matches = list(re.finditer(pattern, text, re.IGNORECASE))
            if matches:
                for match in matches:
                    replacement = random.choice(alternatives)
                    # Preserve case
                    if match.group()[0].isupper():
                        replacement = replacement.capitalize()
                    changes.append(f"Simplified: '{match.group()}' → '{replacement}'")
                    text = text[:match.start()] + replacement + text[match.end():]
        return text, changes

    def _vary_sentence_structure(self, text: str) -> Tuple[str, List[str]]:
        """Vary sentence structure for more natural flow."""
        changes = []
        sentences = text.split('. ')

        # Add variation to sentence starters
        for old_starter, alternatives in self.sentence_starters.items():
            for i, sentence in enumerate(sentences):
                if sentence.startswith(old_starter):
                    new_starter = random.choice(alternatives)
                    if new_starter != old_starter:
                        sentences[i] = sentence.replace(old_starter, new_starter, 1)
                        changes.append(f"Varied sentence starter: '{old_starter}' → '{new_starter}'")

        text = '. '.join(sentences)
        return text, changes

    def _reduce_politeness(self, text: str) -> Tuple[str, List[str]]:
        """Reduce excessive politeness markers."""
        changes = []
        politeness_patterns = [
            (r'\bvery\s+', ''),
            (r'\breally\s+', ''),
            (r'\bquite\s+', ''),
            (r'\bextremely\s+', ''),
            (r'\bhighly\s+', ''),
            (r'\b(kindly|please)\s+consider\s+', 'consider '),
            (r'\bI would (kindly|greatly|humbly) (appreciate|suggest)\s+', 'I appreciate '),
        ]

        for pattern, replacement in politeness_patterns:
            matches = list(re.finditer(pattern, text, re.IGNORECASE))
            if matches:
                for match in matches:
                    changes.append(f"Reduced politeness: '{match.group()}' removed")
                text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)

        return text, changes

    def _calculate_ai_probability(self, text: str) -> int:
        """
        Calculate probability (0-100) that text is AI-generated.

        Higher score = more likely AI-generated
        """
        score = 0
        text_lower = text.lower()

        # Check for AI phrases
        ai_phrase_count = sum(
            1 for pattern, _ in self.ai_phrases
            if re.search(pattern, text_lower)
        )
        score += min(30, ai_phrase_count * 5)

        # Check for AI symbols
        ai_symbol_count = sum(1 for symbol in self.ai_symbols if symbol in text)
        score += min(20, ai_symbol_count * 4)

        # Check for lack of contractions
        words = text.split()
        if len(words) > 50:
            contraction_count = sum(1 for word in words if "'" in word)
            contraction_ratio = contraction_count / len(words)
            if contraction_ratio < 0.02:  # Less than 2% contractions
                score += 20

        # Check for formal language
        formal_word_count = sum(
            1 for word in self.formal_replacements.keys()
            if re.search(r'\b' + word + r'\b', text_lower)
        )
        score += min(15, formal_word_count * 3)

        # Check for repetitive sentence structure
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        if len(sentences) > 3:
            starters = [s.split()[0] if s.split() else '' for s in sentences]
            unique_ratio = len(set(starters)) / len(starters)
            if unique_ratio < 0.6:  # Less than 60% unique starters
                score += 15

        return min(100, score)

    def get_humanization_report(self, result: Dict[str, Any]) -> str:
        """Generate a human-readable humanization report."""
        report = f"""
AI HUMANIZATION REPORT
{'=' * 60}

AI Probability Score:
  Before: {result['ai_probability_before']}/100
  After:  {result['ai_probability_after']}/100
  Improvement: -{result['improvement']} points

Aggressiveness Level: {result['aggressiveness'].upper()}
Total Changes Made: {result['total_changes']}

Changes Applied:
"""
        for i, change in enumerate(result['changes_made'][:10], 1):
            report += f"  {i}. {change}\n"

        if result['total_changes'] > 10:
            report += f"  ... and {result['total_changes'] - 10} more changes\n"

        # Add assessment
        if result['ai_probability_after'] < 20:
            report += "\n✓ TEXT SOUNDS VERY HUMAN-LIKE\n"
        elif result['ai_probability_after'] < 40:
            report += "\n✓ TEXT SOUNDS MOSTLY HUMAN-LIKE\n"
        elif result['ai_probability_after'] < 60:
            report += "\n⚡ TEXT SOUNDS SOMEWHAT HUMAN-LIKE\n"
        else:
            report += "\n⚠️ TEXT STILL SOUNDS AI-GENERATED\n"

        return report
