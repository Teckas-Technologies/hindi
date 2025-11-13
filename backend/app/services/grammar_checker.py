"""
Hindi Grammar Checker Service

This service processes Hindi text and detects grammar, spelling, and style errors.
"""

import time
import uuid
from typing import List, Dict
from grammar_rules.rules import ALL_RULES


class HindiGrammarChecker:
    """Main grammar checker class"""

    def __init__(self):
        self.rules = ALL_RULES

    def check_text(self, text: str) -> Dict:
        """
        Check text for grammar, spelling, and style errors

        Args:
            text: Hindi text to check

        Returns:
            Dictionary containing errors, word count, and processing time
        """
        start_time = time.time()

        errors = []
        # Apply all grammar rules
        for rule in self.rules:
            rule_errors = rule.check(text)
            for error in rule_errors:
                errors.append({
                    'id': str(uuid.uuid4()),
                    'type': rule.rule_type,
                    'message': rule.message,
                    'offset': error['offset'],
                    'length': error['length'],
                    'suggestions': error['suggestions'],
                    'rule': rule.rule_id,
                    'explanation': rule.explanation
                })

        # Calculate word count
        word_count = len(text.split())

        # Calculate processing time
        processing_time = time.time() - start_time

        return {
            'errors': errors,
            'wordCount': word_count,
            'processingTime': round(processing_time, 3)
        }

    def get_stats(self, text: str) -> Dict:
        """Get text statistics"""
        words = text.split()
        return {
            'wordCount': len(words),
            'characterCount': len(text),
            'sentenceCount': text.count('।') + text.count('.'),
        }


# Singleton instance
grammar_checker = HindiGrammarChecker()
