"""
Hinglish to Hindi Transliteration Service

This service converts Roman script (Hinglish) to Devanagari script.
"""

from typing import Dict, List, Tuple


class HindiTransliterator:
    """Transliterate Hinglish (Roman) to Hindi (Devanagari)"""

    def __init__(self):
        # Vowels
        self.vowels = {
            'a': 'अ', 'aa': 'आ', 'i': 'इ', 'ee': 'ई', 'ii': 'ई',
            'u': 'उ', 'oo': 'ऊ', 'uu': 'ऊ',
            'e': 'ए', 'ai': 'ऐ', 'ae': 'ऐ',
            'o': 'ओ', 'au': 'औ', 'ou': 'औ',
        }

        # Consonants (with implicit 'a')
        self.consonants = {
            'ka': 'क', 'kha': 'ख', 'ga': 'ग', 'gha': 'घ', 'nga': 'ङ',
            'cha': 'च', 'chha': 'छ', 'ja': 'ज', 'jha': 'झ', 'nya': 'ञ',
            'ta': 'ट', 'tha': 'ठ', 'da': 'ड', 'dha': 'ढ', 'na': 'ण',
            'ta': 'त', 'tha': 'थ', 'da': 'द', 'dha': 'ध', 'na': 'न',
            'pa': 'प', 'pha': 'फ', 'ba': 'ब', 'bha': 'भ', 'ma': 'म',
            'ya': 'य', 'ra': 'र', 'la': 'ल', 'va': 'व', 'wa': 'व',
            'sha': 'श', 'shha': 'ष', 'sa': 'स', 'ha': 'ह',
            'ksha': 'क्ष', 'tra': 'त्र', 'gya': 'ज्ञ',
            'k': 'क्', 'kh': 'ख्', 'g': 'ग्', 'gh': 'घ्',
            'ch': 'च्', 'chh': 'छ्', 'j': 'ज्', 'jh': 'झ्',
            't': 'त्', 'th': 'थ्', 'd': 'द्', 'dh': 'ध्',
            'p': 'प्', 'ph': 'फ्', 'b': 'ब्', 'bh': 'भ्',
            'm': 'म्', 'y': 'य्', 'r': 'र्', 'l': 'ल्',
            'v': 'व्', 'w': 'व्', 'sh': 'श्', 's': 'स्', 'h': 'ह्',
            'n': 'न्',
        }

        # Matra (vowel signs)
        self.matras = {
            'aa': 'ा', 'a': '', 'i': 'ि', 'ee': 'ी', 'ii': 'ी',
            'u': 'ु', 'oo': 'ू', 'uu': 'ू',
            'e': 'े', 'ai': 'ै',
            'o': 'ो', 'au': 'ौ',
        }

        # Common Hindi words (for better accuracy)
        self.common_words = {
            'namaste': 'नमस्ते',
            'namaskar': 'नमस्कार',
            'dhanyavaad': 'धन्यवाद',
            'shukriya': 'शुक्रिया',
            'kaise': 'कैसे',
            'kaise ho': 'कैसे हो',
            'haan': 'हाँ',
            'nahi': 'नहीं',
            'hain': 'हैं',
            'hai': 'है',
            'main': 'मैं',
            'aap': 'आप',
            'tum': 'तुम',
            'hum': 'हम',
            'ye': 'ये',
            'woh': 'वो',
            'kya': 'क्या',
            'kaun': 'कौन',
            'kab': 'कब',
            'kahan': 'कहाँ',
            'kyun': 'क्यों',
            'kaise': 'कैसे',
            'kitna': 'कितना',
            'achha': 'अच्छा',
            'accha': 'अच्छा',
            'bahut': 'बहुत',
            'thoda': 'थोड़ा',
            'zyada': 'ज़्यादा',
            'kam': 'कम',
            'bhi': 'भी',
            'bada': 'बड़ा',
            'chota': 'छोटा',
            'school': 'स्कूल',
            'college': 'कॉलेज',
            'india': 'भारत',
            'bharat': 'भारत',
            'hindi': 'हिंदी',
        }

    def transliterate(self, text: str) -> Dict:
        """
        Transliterate Hinglish text to Hindi

        Args:
            text: Hinglish text in Roman script

        Returns:
            Dictionary with transliterated text and alternatives
        """
        text = text.lower().strip()

        # Check if it's a common word
        if text in self.common_words:
            return {
                'transliterated': self.common_words[text],
                'alternatives': []
            }

        # Simple word-by-word transliteration
        words = text.split()
        transliterated_words = []

        for word in words:
            if word in self.common_words:
                transliterated_words.append(self.common_words[word])
            else:
                transliterated_words.append(self._transliterate_word(word))

        result = ' '.join(transliterated_words)

        return {
            'transliterated': result,
            'alternatives': self._get_alternatives(text)
        }

    def _transliterate_word(self, word: str) -> str:
        """Transliterate a single word"""
        if not word:
            return ''

        result = ''
        i = 0
        while i < len(word):
            # Try to match longest consonant/vowel sequence
            matched = False

            # Try 4-char, 3-char, 2-char, 1-char matches
            for length in [4, 3, 2, 1]:
                if i + length <= len(word):
                    substring = word[i:i+length]

                    # Check consonants
                    if substring in self.consonants:
                        result += self.consonants[substring]
                        i += length
                        matched = True
                        break

                    # Check vowels (only if at start or after space)
                    if (i == 0 or word[i-1] == ' ') and substring in self.vowels:
                        result += self.vowels[substring]
                        i += length
                        matched = True
                        break

            if not matched:
                # If no match found, add the character as-is
                result += word[i]
                i += 1

        return result

    def _get_alternatives(self, text: str) -> List[str]:
        """Get alternative transliterations"""
        # For now, return empty list. Can be enhanced with multiple options
        return []


# Singleton instance
transliterator = HindiTransliterator()
