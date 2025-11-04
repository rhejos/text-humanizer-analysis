"""
Clarification Question Engine

Analyzes text to identify missing information and generates intelligent,
contextual clarification questions to improve document quality.
"""

import re
from typing import Dict, List, Any, Optional


class ClarificationEngine:
    """Generates intelligent clarification questions based on text gaps."""

    def __init__(self):
        """Initialize clarification patterns and question templates."""
        self.gap_patterns = self._initialize_gap_patterns()
        self.question_templates = self._initialize_question_templates()

    def _initialize_gap_patterns(self) -> Dict[str, List[Dict[str, Any]]]:
        """Initialize patterns for detecting different types of gaps."""
        return {
            'vague_achievements': [
                {
                    'pattern': r'\b(improved|increased|decreased|reduced|enhanced|optimized)\s+(\w+)',
                    'type': 'quantification',
                    'priority': 'high',
                },
                {
                    'pattern': r'\b(managed|led|supervised|coordinated)\s+(\w+)',
                    'type': 'team_size',
                    'priority': 'high',
                },
                {
                    'pattern': r'\b(developed|created|built|designed)\s+(\w+)',
                    'type': 'scope',
                    'priority': 'medium',
                },
            ],
            'missing_dates': [
                {
                    'pattern': r'\b(worked|employed|studied|attended)\s+(?!.*\d{4})',
                    'type': 'dates',
                    'priority': 'high',
                },
                {
                    'pattern': r'\b(company|university|college|school)\b(?!.*\d{4})',
                    'type': 'dates',
                    'priority': 'medium',
                },
            ],
            'missing_locations': [
                {
                    'pattern': r'\b(company|organization|university|college)\b(?!.*(,\s*[A-Z]{2}|,\s*[A-Z][a-z]+))',
                    'type': 'location',
                    'priority': 'medium',
                },
            ],
            'missing_details': [
                {
                    'pattern': r'\b(project|initiative|program)\b(?!.*\b(for|at|with|using)\b)',
                    'type': 'context',
                    'priority': 'medium',
                },
                {
                    'pattern': r'\b(tools?|technologies|software)\s+\w+\b',
                    'type': 'technical_details',
                    'priority': 'low',
                },
            ],
            'ambiguous_references': [
                {
                    'pattern': r'\b(they|them|their|it|this|that|these|those)\b',
                    'type': 'pronoun',
                    'priority': 'low',
                },
            ],
            'missing_contact': [
                {
                    'pattern': r'^(?!.*@)(?!.*\d{3}[-.]?\d{3}[-.]?\d{4})',
                    'type': 'contact_info',
                    'priority': 'high',
                },
            ],
        }

    def _initialize_question_templates(self) -> Dict[str, List[str]]:
        """Initialize question templates for different gap types."""
        return {
            'quantification': [
                "You mentioned '{text}'. Can you quantify this? (e.g., by what percentage or amount?)",
                "For '{text}', what was the measurable impact? (%, $, time saved, etc.)",
                "Can you provide specific metrics for '{text}'?",
            ],
            'team_size': [
                "You mentioned '{text}'. How many people were on your team?",
                "For '{text}', what was the team size or number of direct reports?",
                "How many people did you {action} in this role?",
            ],
            'scope': [
                "What was the scope or scale of '{text}'? (users, budget, timeline, etc.)",
                "Can you provide more details about '{text}'? (technologies used, duration, impact)",
                "For '{text}', what was the timeframe and budget involved?",
            ],
            'dates': [
                "What dates did you {action}? (Month/Year to Month/Year)",
                "When did this experience occur? Please provide start and end dates.",
                "What was the timeframe for this? (e.g., Jan 2020 - Dec 2022)",
            ],
            'location': [
                "What city and state is {entity} located in?",
                "Please provide the location for {entity}.",
                "Where is {entity} based?",
            ],
            'context': [
                "What was your specific role in '{text}'?",
                "Can you provide more context about '{text}'? (purpose, outcome, your contribution)",
                "What was the goal and result of '{text}'?",
            ],
            'technical_details': [
                "What specific {item} did you use or work with?",
                "Can you list the technologies/tools you used?",
                "Which {item} were most important in this role?",
            ],
            'pronoun': [
                "The text uses '{pronoun}'. Can you specify what this refers to?",
                "Please clarify what '{pronoun}' refers to in this context.",
            ],
            'contact_info': [
                "Please provide your contact information (email and phone number).",
                "What is your email address and phone number?",
                "How can employers contact you? (email and phone)",
            ],
            'gpa': [
                "What was your GPA for your {degree}?",
                "Please provide your GPA if 3.0 or higher.",
            ],
            'job_title': [
                "What was your official job title?",
                "Please provide your specific job title at {company}.",
            ],
            'responsibilities': [
                "What were your main responsibilities in this role?",
                "Can you describe your day-to-day duties?",
                "What were the key tasks you performed?",
            ],
            'achievements': [
                "What were your top 3 achievements in this role?",
                "What are you most proud of accomplishing?",
                "What specific results did you deliver?",
            ],
            'seniority_level': [
                "What seniority level are you targeting? (Entry, Mid, Senior, Director, Executive)",
                "How many years of experience do you have?",
                "What level position are you applying for?",
            ],
        }

    def generate_questions(self, text: str, document_type: str = 'resume',
                          job_title: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate clarification questions based on text analysis.

        Args:
            text: The text to analyze
            document_type: Type of document ('resume', 'cover_letter', etc.)
            job_title: Target job title (optional)

        Returns:
            Dictionary containing questions and analysis
        """
        questions = []
        gaps_found = []

        # Detect different types of gaps
        for gap_category, patterns in self.gap_patterns.items():
            for pattern_info in patterns:
                matches = list(re.finditer(pattern_info['pattern'], text, re.IGNORECASE | re.MULTILINE))

                for match in matches:
                    question = self._generate_question_for_match(
                        match, pattern_info['type'], text
                    )

                    if question and not self._is_duplicate_question(question, questions):
                        questions.append({
                            'question': question,
                            'type': pattern_info['type'],
                            'priority': pattern_info['priority'],
                            'matched_text': match.group() if match else None,
                            'category': gap_category,
                        })

                        gaps_found.append({
                            'category': gap_category,
                            'type': pattern_info['type'],
                            'text': match.group() if match else None,
                        })

        # Document-specific questions
        if document_type == 'resume':
            questions.extend(self._get_resume_specific_questions(text, job_title))
        elif document_type == 'cover_letter':
            questions.extend(self._get_cover_letter_questions(text))

        # Sort by priority
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        questions.sort(key=lambda x: priority_order.get(x.get('priority', 'low'), 2))

        # Limit to reasonable number
        questions = questions[:15]

        return {
            'questions': questions,
            'total_questions': len(questions),
            'gaps_found': gaps_found,
            'gap_summary': self._generate_gap_summary(gaps_found),
            'completeness_score': self._calculate_completeness_score(text, gaps_found),
        }

    def _generate_question_for_match(self, match: re.Match, gap_type: str, text: str) -> Optional[str]:
        """Generate a specific question based on the match and gap type."""
        if gap_type not in self.question_templates:
            return None

        templates = self.question_templates[gap_type]
        template = templates[0]  # Use first template for consistency

        # Extract context
        matched_text = match.group() if match else ""

        # Customize question based on type
        if gap_type == 'quantification':
            return template.format(text=matched_text)
        elif gap_type == 'team_size':
            action = self._extract_action_verb(matched_text)
            return template.format(text=matched_text, action=action)
        elif gap_type == 'scope':
            return template.format(text=matched_text)
        elif gap_type == 'dates':
            action = self._extract_action_verb(matched_text)
            return template.format(action=action)
        elif gap_type == 'location':
            entity = self._extract_entity(matched_text)
            return template.format(entity=entity)
        elif gap_type == 'technical_details':
            item = self._extract_technical_item(matched_text)
            return template.format(item=item)
        elif gap_type == 'pronoun':
            return template.format(pronoun=matched_text)
        else:
            return template

    def _extract_action_verb(self, text: str) -> str:
        """Extract action verb from text."""
        verbs = ['worked', 'employed', 'studied', 'attended', 'managed', 'led', 'supervised']
        for verb in verbs:
            if verb in text.lower():
                return verb
        return 'work'

    def _extract_entity(self, text: str) -> str:
        """Extract entity (company, university, etc.) from text."""
        entities = ['company', 'organization', 'university', 'college', 'school']
        for entity in entities:
            if entity in text.lower():
                return f"this {entity}"
        return "this organization"

    def _extract_technical_item(self, text: str) -> str:
        """Extract technical item type from text."""
        if 'tool' in text.lower():
            return 'tools'
        elif 'technolog' in text.lower():
            return 'technologies'
        elif 'software' in text.lower():
            return 'software'
        return 'technologies/tools'

    def _is_duplicate_question(self, question: str, existing_questions: List[Dict]) -> bool:
        """Check if question is duplicate or very similar."""
        question_lower = question.lower()
        for existing in existing_questions:
            if question_lower == existing['question'].lower():
                return True
            # Check for similar questions (basic similarity check)
            existing_lower = existing['question'].lower()
            if len(set(question_lower.split()) & set(existing_lower.split())) > len(question_lower.split()) * 0.7:
                return True
        return False

    def _get_resume_specific_questions(self, text: str, job_title: Optional[str]) -> List[Dict]:
        """Generate resume-specific clarification questions."""
        questions = []

        # Check for contact info
        has_email = bool(re.search(r'\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b', text, re.IGNORECASE))
        has_phone = bool(re.search(r'\d{3}[-.]?\d{3}[-.]?\d{4}', text))

        if not has_email or not has_phone:
            questions.append({
                'question': 'Please provide your complete contact information (email and phone number).',
                'type': 'contact_info',
                'priority': 'high',
                'matched_text': None,
                'category': 'missing_contact',
            })

        # Check for education GPA
        if 'education' in text.lower() or 'university' in text.lower() or 'college' in text.lower():
            if not re.search(r'gpa|grade point', text, re.IGNORECASE):
                questions.append({
                    'question': 'What was your GPA? (Include if 3.0 or higher)',
                    'type': 'gpa',
                    'priority': 'medium',
                    'matched_text': None,
                    'category': 'missing_details',
                })

        # Check for seniority level clarity
        if not job_title:
            questions.append({
                'question': 'What seniority level are you targeting? (Entry/Mid/Senior/Director/Executive)',
                'type': 'seniority_level',
                'priority': 'high',
                'matched_text': None,
                'category': 'missing_details',
            })

        # Check for vague job descriptions
        if re.search(r'\b(responsibilities include|responsible for)\b', text, re.IGNORECASE):
            if not re.search(r'\d+%|\$\d+|\d+\+', text):
                questions.append({
                    'question': 'Can you quantify your achievements with specific metrics (%, $, numbers)?',
                    'type': 'achievements',
                    'priority': 'high',
                    'matched_text': None,
                    'category': 'vague_achievements',
                })

        return questions

    def _get_cover_letter_questions(self, text: str) -> List[Dict]:
        """Generate cover letter-specific questions."""
        questions = []

        # Check for company name
        if not re.search(r'\b(company|organization|firm)\b.*\b([A-Z][a-z]+\s*)+\b', text):
            questions.append({
                'question': 'What is the name of the company you are applying to?',
                'type': 'company_name',
                'priority': 'high',
                'matched_text': None,
                'category': 'missing_details',
            })

        # Check for position title
        if not re.search(r'\b(position|role|job)\b.*\b([A-Z][a-z]+\s*)+\b', text):
            questions.append({
                'question': 'What is the specific position title you are applying for?',
                'type': 'position',
                'priority': 'high',
                'matched_text': None,
                'category': 'missing_details',
            })

        # Check for specific examples
        if not re.search(r'\b(example|instance|experience|achieved)\b', text, re.IGNORECASE):
            questions.append({
                'question': 'Can you provide specific examples of your relevant experience or achievements?',
                'type': 'examples',
                'priority': 'high',
                'matched_text': None,
                'category': 'missing_details',
            })

        return questions

    def _generate_gap_summary(self, gaps: List[Dict]) -> Dict[str, int]:
        """Generate summary of gaps found."""
        summary = {}
        for gap in gaps:
            category = gap['category']
            summary[category] = summary.get(category, 0) + 1
        return summary

    def _calculate_completeness_score(self, text: str, gaps: List[Dict]) -> int:
        """
        Calculate completeness score (0-100) based on missing information.

        Higher score = more complete document
        """
        base_score = 100

        # Deduct points for each gap
        gap_penalties = {
            'vague_achievements': 10,
            'missing_dates': 8,
            'missing_locations': 5,
            'missing_details': 6,
            'ambiguous_references': 3,
            'missing_contact': 15,
        }

        for gap in gaps:
            category = gap['category']
            penalty = gap_penalties.get(category, 5)
            base_score -= penalty

        # Check for positive indicators
        has_metrics = bool(re.search(r'\d+%|\$\d+|\d+\+', text))
        has_dates = bool(re.search(r'\d{4}', text))
        has_contact = bool(re.search(r'@', text))

        if has_metrics:
            base_score += 10
        if has_dates:
            base_score += 5
        if has_contact:
            base_score += 5

        return max(0, min(100, base_score))

    def apply_clarifications(self, original_text: str, clarifications: Dict[str, str]) -> str:
        """
        Apply user-provided clarifications to improve text.

        Args:
            original_text: Original text
            clarifications: Dictionary mapping question IDs to answers

        Returns:
            Improved text with clarifications incorporated
        """
        improved_text = original_text

        # This is a simplified implementation
        # In a real application, you'd use NLP to intelligently insert the clarifications

        for question_id, answer in clarifications.items():
            if answer.strip():
                # Add the clarification as context
                # This is a basic implementation - can be made more sophisticated
                improved_text += f"\n{answer}"

        return improved_text

    def get_question_report(self, analysis: Dict[str, Any]) -> str:
        """Generate a human-readable clarification report."""
        report = f"""
CLARIFICATION QUESTIONS REPORT
{'=' * 60}

Document Completeness Score: {analysis['completeness_score']}/100
Total Gaps Found: {len(analysis['gaps_found'])}
Questions Generated: {analysis['total_questions']}

Gap Summary:
"""
        for category, count in analysis['gap_summary'].items():
            report += f"  • {category.replace('_', ' ').title()}: {count}\n"

        report += "\nPRIORITY QUESTIONS:\n"
        report += "=" * 60 + "\n\n"

        for i, q in enumerate(analysis['questions'][:10], 1):
            priority_symbol = '🔴' if q['priority'] == 'high' else '🟡' if q['priority'] == 'medium' else '🟢'
            report += f"{i}. {priority_symbol} {q['question']}\n"
            if q['matched_text']:
                report += f"   Context: \"{q['matched_text']}\"\n"
            report += "\n"

        if analysis['total_questions'] > 10:
            report += f"... and {analysis['total_questions'] - 10} more questions\n"

        return report
