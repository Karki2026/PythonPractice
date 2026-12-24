from collections import Counter
def top_occurring(items):
  if not items:
    return None
  counts = Counter(items)
  return max(counts, key=counts.get)
nums = [1, 2, 2, 3, 3, 3, 4,5,6]
print(top_occurring(nums))