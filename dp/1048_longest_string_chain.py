"""LeetCode 1048 - Longest String Chain (Medium)

Thought process:
1. A chain grows by inserting exactly one letter each step, so a word of length
   L can only follow a word of length L-1. Sorting words by length gives a
   natural DP order: every possible predecessor is processed first.
2. State: best[w] = length of the longest chain ending at word w.
3. Transition: instead of comparing w against every shorter word (O(n^2 * L)),
   generate w's predecessors directly -- delete each of its L characters.
   best[w] = 1 + max(best[w minus char i]) over predecessors that exist.
4. Why deletion instead of insertion: a word has only L deletions but 26*(L+1)
   insertions, and a hash map lookup tells us instantly whether a deleted form
   is a real word we've already scored.
5. Answer = max over all best[w].

Complexity: O(n log n + n * L^2) time (L deletions, each building an O(L)
string), O(n * L) space for the map.
"""
from typing import Dict, List


def longest_str_chain(words: List[str]) -> int:
    best: Dict[str, int] = {}
    answer = 0
    for word in sorted(words, key=len):
        length = 1
        for i in range(len(word)):
            prev = word[:i] + word[i + 1:]
            if prev in best:
                length = max(length, best[prev] + 1)
        best[word] = length
        answer = max(answer, length)
    return answer


if __name__ == "__main__":
    assert longest_str_chain(["a", "b", "ba", "bca", "bda", "bdca"]) == 4
    assert longest_str_chain(["xbc", "pcxbcf", "xb", "cxbc", "pcxbc"]) == 5
    assert longest_str_chain(["abcd", "dbqca"]) == 1
    assert longest_str_chain(["a"]) == 1
    print(longest_str_chain(["a", "b", "ba", "bca", "bda", "bdca"]))
    print("All Longest String Chain tests passed.")
