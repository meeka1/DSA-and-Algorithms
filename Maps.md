### HashMaps

- Dictionary in Python;

#### Benefits of HashMaps:
- custom keys are easier for software engineers to work with;
- hashmaps allow for search in O(1), whereas arrays/linked lists are O(n);

#### Characteristics of hashmaps:
- keys in hashmaps are immutable data type (meaning that once they are defined, they cannot be undefined);
- cannot assign immutable data type to a key, e.g. unhashable type: list;

#### Coding hashmaps:
- in a default way of creating a dictionary in python, you first have to initialize the key with empty value, and then only assign some value to it;
- but in order to avoid this unnecessary stuff, you can use defaultdict(), in which all keys are already initialized;

example with defaultdict():
```
from collections import defaultdict
city_map = defaultdict(list)

cities = ["Calgary", "Vancouver", "Toronto"]
city_map["Canada"] += cities
```

##### Retrieving data:
- hashmap.keys()
- hashmap.values()
- hashmap.items()

#### Leetcode coding problem example.
49. Group Anagrams
```
def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    anagrams = defaultdict(list)
    results = []

    for s in strs:
        sorted_letters = tuple(sorted(s))
        anagrams[sorted_letters].append(s)

    return list(anagrams.values())
```