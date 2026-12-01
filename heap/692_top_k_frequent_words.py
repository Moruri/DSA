"""LeetCode 692 - Top K Frequent Words (Medium)

Problem: given a list of words and k, return the k most frequent words,
sorted by frequency (high to low); ties are broken alphabetically.

Thought process:
1. Counting is the easy part: one pass with a Counter gives freq[word].
2. The real question is the ORDER. "Better" means (higher count, then
   smaller word). Encode that as a single sort key: (-count, word).
   Python compares tuples left to right, so this one key handles both rules.
3. We only need the best k, not a full sort. Keep a size-k min-heap of the
   *worst* candidate on top and pop it whenever the heap grows past k.
   The trick: a min-heap pops the smallest item, so the item on top must be
   the "least good" one. Wrap words in a class whose < means "worse":
   lower count, or same count and alphabetically LATER.
4. At the end the heap holds the k best; pop them all (worst first) and
   reverse.
5. Simpler alternative that is often fine in interviews:
   heapq.nsmallest(k, freq, key=lambda w: (-freq[w], w)) - same idea,
   the library keeps the bounded heap for us. Both shown below.

Complexity: O(n log k) time with the bounded heap (n = distinct words),
O(n) space for the counts.
"""
import heapq
from collections import Counter
from typing import List


class _Worse:
    """Heap entry whose ordering puts the WORST word on top of a min-heap."""

    __slots__ = ("count", "word")

    def __init__(self, count: int, word: str):
        self.count = count
        self.word = word

    def __lt__(self, other: "_Worse") -> bool:
        if self.count != other.count:
            return self.count < other.count        # fewer occurrences = worse
        return self.word > other.word              # later alphabetically = worse


def top_k_frequent(words: List[str], k: int) -> List[str]:
    freq = Counter(words)
    heap: List[_Worse] = []
    for word, count in freq.items():
        heapq.heappush(heap, _Worse(count, word))
        if len(heap) > k:
            heapq.heappop(heap)                    # evict the current worst
    out = []
    while heap:
        out.append(heapq.heappop(heap).word)
    return out[::-1]                               # best first


def top_k_frequent_simple(words: List[str], k: int) -> List[str]:
    freq = Counter(words)
    return heapq.nsmallest(k, freq, key=lambda w: (-freq[w], w))


if __name__ == "__main__":
    cases = [
        (["i", "love", "leetcode", "i", "love", "coding"], 2, ["i", "love"]),
        (["the", "day", "is", "sunny", "the", "the", "the",
          "sunny", "is", "is"], 4, ["the", "is", "sunny", "day"]),
        (["b", "a", "c"], 2, ["a", "b"]),          # all ties -> alphabetical
    ]
    for words, k, want in cases:
        assert top_k_frequent(words, k) == want, (words, k)
        assert top_k_frequent_simple(words, k) == want, (words, k)
    print("692 Top K Frequent Words: all tests passed")
