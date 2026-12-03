class Solution:

    def encode(self, strs: List[str]) -> str:
        total_strings = f"{len(strs):02d}"
        str_lens = "".join([f"{len(string):03d}" for string in strs])
        combined_input = "".join(strs)
        encoded_str = total_strings + str_lens + combined_input
        print(f"{encoded_str=}")
        return encoded_str

    def decode(self, s: str) -> List[str]:
        total_string = int(s[:2])

        result = []
        pointer = 2
        string_lens = []
        for idx in range(total_string):
            curr_len = int(s[pointer: pointer+3])
            string_lens.append(curr_len)
            pointer += 3

        for idx in range(total_string):
            curr_len = string_lens[idx]
            curr_string = s[pointer:pointer+curr_len]
            result.append(curr_string)
            pointer += curr_len

        return result
