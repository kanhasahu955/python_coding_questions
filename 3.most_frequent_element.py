from collections import Counter;

def most_frequent(nums,k):
    count = Counter(nums);
    
    return [item for item,count in count.most_common(k)]
lst = [3, 1, 4, 4, 5, 2, 6, 1]
k = 2
print(most_frequent(lst,k))