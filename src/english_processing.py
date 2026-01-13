from nltk.stem.snowball import EnglishStemmer
from nltk.tokenize import word_tokenize
from nltk.corpus import wordnet
import enchant

stemmer = EnglishStemmer()
d_us = enchant.Dict('en_US')
d_gb = enchant.Dict('en_GB')
STREAK_INDICATOR = '🔥'

def shortest_available_stem(word: str):
    return stemmer.stem(word)

def _tokenize_message(msg: str):
    try:
        return word_tokenize(msg)
    except:
        return msg.split(' ') #if the real human tokenizer fails, default to naive tokenization instead
    
def _real_english_word(word: str, blacklist, whitelist) -> bool:
    return word != '' and word not in blacklist and (d_us.check(word) or d_gb.check(word) or word in whitelist)

def is_word_candidate(msg: str) -> bool:
    msg_tokens = _tokenize_message(msg)
    return (len(msg_tokens) == 1 or msg_tokens[1][0] == '(')
    
def get_word_of_the_day(msg: str, blacklist, whitelist) -> str | None:
    word_candidate = get_word_candidate(msg)
    if word_candidate is not None and _real_english_word(word_candidate, blacklist, whitelist):
            return word_candidate
    return None

def get_word_candidate(msg: str) -> str | None:
    msg_tokens = _tokenize_message(msg)
    if len(msg_tokens) > 0:
        first_word = msg_tokens[0].lower()
        if is_word_candidate(msg):
            return first_word
        
def update_streak_name(username: str, streak_count: int) -> str:
    streak_info_loc = username.find('🔥')
    if int(username[streak_info_loc + 1:-1]) == streak_count:
        return username
    streak_suffix = " {}{}{}".format(STREAK_INDICATOR, streak_count, STREAK_INDICATOR) if streak_count > 0 else ""
    if streak_info_loc == -1:
        return username + streak_suffix
    else:
        return username[0:streak_info_loc - 1] + streak_suffix