### HashMaps

- Dictionary is a Python-specific implementation of hash table (a.k.a hashmap);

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

What is a Hash?
```
def hash(input_string, base, mod):
    hash_value = 0
    for char in input_string:
        hash_value = (hash_value * base + ord(char)) % mod
       
    return hash_value
```

A hash function takes any input data (e.g. string or a number) and converts it into a fixed-size value, called a hash code.

Why is it useful?
Comparing hash code is very fast - it takes constant time O(1). This is much quicker than comparing the original data which might take O(n).

Example:
"Imagine this is a very long text" ——————→ Hash function ——————→ 32454545

Time Complexity: O(n)
Space Complexity: O(1)

##### Defining `base` and `mod`

When creating your own hash function, it’s important to choose values for **`base`** and **`mod`** to avoid **collisions**.

- **`base`** – Pick a prime number between **100 and 1,000** (it helps reduce collisions).
- **`mod`** – Choose the largest prime number that can fit into the data type you're using. Typically, this is a number greater than **1 billion**.

##### Collision
Collision occurs in hashing when two different input values yield the same hash code. Efficient collision handling is critical to maintaining the efficiency of hash tables.

Ways to handle collision:
1. Chaining
2. Linear probing

**Usage:**
Hash tables are used in various applications such as database indexing for quick record retrieval, caches for efficient data storage and retrieval, symbol tables in compilers for mapping variable names, associative arrays in programming languages, set data structures for storing unique elements, routing tables in networking, and secure password management.
