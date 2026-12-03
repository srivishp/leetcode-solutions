class Solution:
    def isPalindrome(self, s: str) -> bool:
        # r tells python to consider a raw string & include backslashes
        # ^ ignores all characters in the array
        # '' replaces the non-alphanumeric characters with ''
        # s is the string on which we are performing this regex
        clean_text = re.sub(r"[^a-zA-Z0-9]", "", s)
        clean_text = clean_text.lower()
        return clean_text == clean_text[::-1]
