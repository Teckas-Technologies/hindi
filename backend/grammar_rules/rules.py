"""
Hindi Grammar Rules for GoHindi

This module contains rule-based grammar checking patterns for Hindi language.
"""

import re
from typing import List, Dict, Tuple


class GrammarRule:
    """Base class for grammar rules"""

    def __init__(self, rule_id: str, rule_type: str, message: str, explanation: str):
        self.rule_id = rule_id
        self.rule_type = rule_type  # grammar, spelling, style
        self.message = message
        self.explanation = explanation

    def check(self, text: str) -> List[Dict]:
        """Check text for errors. Returns list of errors."""
        raise NotImplementedError


class SubjectVerbGenderAgreementRule(GrammarRule):
    """
    Rule 1: Check subject-verb gender agreement
    Example: लड़की गया → लड़की गई (feminine subject needs feminine verb)
    """

    def __init__(self):
        super().__init__(
            rule_id="SUBJECT_VERB_GENDER",
            rule_type="grammar",
            message="क्रिया का लिंग कर्ता से मेल नहीं खाता",
            explanation="क्रिया का लिंग (gender) कर्ता (subject) के लिंग से मेल खाना चाहिए"
        )

        # Patterns: (feminine noun, masculine verb) - should be corrected
        self.error_patterns = [
            # Feminine nouns with wrong verb forms
            (r'(लड़की|बच्ची|महिला|माता|बहन)\s+(गया|खाया|आया|गए)', ['गई', 'खाई', 'आई', 'गईं']),
            (r'(लड़की|बच्ची|महिला)\s+खेल\s+रहा\s+है', ['खेल रही है']),
            (r'(लड़की|बच्ची|महिला)\s+जा\s+रहा\s+है', ['जा रही है']),

            # Masculine nouns with wrong verb forms
            (r'(लड़का|बच्चा|पुरुष|पिता|भाई)\s+(गई|खाई|आई)', ['गया', 'खाया', 'आया']),
            (r'(लड़का|बच्चा|पुरुष)\s+खेल\s+रही\s+है', ['खेल रहा है']),
        ]

    def check(self, text: str) -> List[Dict]:
        errors = []
        for pattern, suggestions in self.error_patterns:
            for match in re.finditer(pattern, text):
                errors.append({
                    'offset': match.start(),
                    'length': match.end() - match.start(),
                    'suggestions': suggestions,
                    'original': match.group()
                })
        return errors


class PluralAgreementRule(GrammarRule):
    """
    Rule 2: Check plural agreement
    Example: लड़के खेल रहा है → लड़के खेल रहे हैं
    """

    def __init__(self):
        super().__init__(
            rule_id="PLURAL_AGREEMENT",
            rule_type="grammar",
            message="क्रिया की संख्या कर्ता से मेल नहीं खाती",
            explanation="बहुवचन कर्ता के साथ बहुवचन क्रिया का प्रयोग होना चाहिए"
        )

        self.error_patterns = [
            # Plural noun with singular verb
            (r'(लड़के|लड़कियाँ|बच्चे)\s+खेल\s+रहा\s+है', ['खेल रहे हैं', 'खेल रही हैं']),
            (r'(लड़के|बच्चे)\s+जा\s+रहा\s+है', ['जा रहे हैं']),
            (r'(लड़कियाँ|बच्चियाँ)\s+जा\s+रहा\s+है', ['जा रही हैं']),
            (r'(लड़के|लड़कियाँ)\s+है', ['हैं']),
        ]

    def check(self, text: str) -> List[Dict]:
        errors = []
        for pattern, suggestions in self.error_patterns:
            for match in re.finditer(pattern, text):
                errors.append({
                    'offset': match.start(),
                    'length': match.end() - match.start(),
                    'suggestions': suggestions,
                    'original': match.group()
                })
        return errors


class CommonSpellingMistakesRule(GrammarRule):
    """
    Rule 3: Common spelling mistakes
    """

    def __init__(self):
        super().__init__(
            rule_id="COMMON_SPELLING",
            rule_type="spelling",
            message="वर्तनी की सामान्य गलती",
            explanation="यह शब्द अक्सर गलत लिखा जाता है"
        )

        # Dictionary of common mistakes
        self.mistakes = {
            'विधालय': 'विद्यालय',
            'गरम': 'गर्म',
            'सुरज': 'सूरज',
            'पुजा': 'पूजा',
            'शुरु': 'शुरू',
            'बरसात': 'बारिश',
            'अधयापक': 'अध्यापक',
            'गरीबी': 'ग़रीबी',
            'खुशी': 'ख़ुशी',
            'किताब': 'क़िताब',
        }

    def check(self, text: str) -> List[Dict]:
        errors = []
        for wrong, correct in self.mistakes.items():
            # Find all occurrences of the wrong spelling
            pattern = r'\b' + re.escape(wrong) + r'\b'
            for match in re.finditer(pattern, text):
                errors.append({
                    'offset': match.start(),
                    'length': len(wrong),
                    'suggestions': [correct],
                    'original': wrong
                })
        return errors


class TenseConsistencyRule(GrammarRule):
    """
    Rule 4: Tense consistency check
    Example: कल मैं बाजार जा रहा हूँ → कल मैं बाजार जाऊंगा
    """

    def __init__(self):
        super().__init__(
            rule_id="TENSE_CONSISTENCY",
            rule_type="grammar",
            message="काल (tense) में असंगति",
            explanation="भविष्य के समय सूचक शब्दों के साथ भविष्यकाल का प्रयोग करें"
        )

        self.error_patterns = [
            # Future time indicators with present continuous
            (r'कल\s+.*\s+(रहा हूँ|रही हूँ|रहे हैं)', ['जाऊंगा', 'जाएगा', 'जाएंगे']),
            (r'आने वाले\s+.*\s+(है|हैं|था|थे)', ['होगा', 'होंगे']),

            # Past time indicators with present tense
            (r'कल\s+.*\s+(जाता हूँ|जाती हूँ)', ['गया', 'गई']),
        ]

    def check(self, text: str) -> List[Dict]:
        errors = []
        for pattern, suggestions in self.error_patterns:
            for match in re.finditer(pattern, text):
                errors.append({
                    'offset': match.start(),
                    'length': match.end() - match.start(),
                    'suggestions': suggestions,
                    'original': match.group()
                })
        return errors


class CaseMarkerRule(GrammarRule):
    """
    Rule 5: Case marker (vibhakti) errors
    Example: मैं दिल्ली में जाता हूँ → मैं दिल्ली जाता हूँ
    """

    def __init__(self):
        super().__init__(
            rule_id="CASE_MARKER",
            rule_type="grammar",
            message="विभक्ति (case marker) का गलत प्रयोग",
            explanation="कुछ क्रियाओं के साथ विशिष्ट विभक्तियों का प्रयोग होता है"
        )

        self.error_patterns = [
            # Wrong case markers
            (r'(में|पर)\s+जाता\s+(हूँ|है|हैं)', ['को']),
            (r'को\s+बैठा\s+(हूँ|है)', ['पर', 'में']),
        ]

    def check(self, text: str) -> List[Dict]:
        errors = []
        for pattern, suggestions in self.error_patterns:
            for match in re.finditer(pattern, text):
                errors.append({
                    'offset': match.start(),
                    'length': match.end() - match.start(),
                    'suggestions': suggestions,
                    'original': match.group()
                })
        return errors


# List of all rules
ALL_RULES = [
    SubjectVerbGenderAgreementRule(),
    PluralAgreementRule(),
    CommonSpellingMistakesRule(),
    TenseConsistencyRule(),
    CaseMarkerRule(),
]
