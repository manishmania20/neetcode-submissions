class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ""
        for word in strs:
            encode += str(len(word)) + "#" + word
        return encode
    
    def decode(self, s: str) -> List[str]:
        i, decode = 0, []
        while i < len(s):
            pos = s.find("#",i)
            word_length = int(s[i:pos])
            word = s[pos+1:pos+1+word_length]
            decode.append(word)
            i = pos+1+word_length
        return decode
