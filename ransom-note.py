class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        mHash = {}
        for m in magazine:
            mHash[m] = mHash.get(m, 0) + 1
        
        for r in ransomNote:
            # For a ransomNote to be valid, it MUST be in the magazine and it MUST have a non-zero count
            # Or else it fails and returns false
            if r in mHash and mHash[r] > 0:
                mHash[r] -= 1
            else:
                return False
        return True
