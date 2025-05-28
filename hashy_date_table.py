from __future__ import annotations

from data_structures.hash_table_linear_probing import LinearProbeTable

from datetime import date   # Import date from datetime library

class HashyDateTable(LinearProbeTable[str]):
    """
    HashyDateTable assumed the keys are strings representing dates, and therefore tries to
    produce a balanced, uniform distribution of keys across the table.

    Conflicts are resolved using Linear Probing.
    
    All values will also be strings.
    """
    def __init__(self) -> None:
        """
        Initialise the Hash Table with with increments of 366 as the table size.
        This means, initially we will have 366 slots, once they are full, we will have 4 * 366 slots, and so on.

        No complexity is required for this function.
        Do not make any changes to this function.
        """
        LinearProbeTable.__init__(self, (366, 4 * 366, 16 * 366))

    def hash(self, key: str) -> int:
        """
        Hash a key for insert/retrieve/update into the hashtable.
        The key will always be exactly 10 characters long and can be any of these formats, but nothing else:
        - DD/MM/YYYY
        - DD-MM-YYYY
        - YYYY/MM/DD
        - YYYY-MM-DD

        The function assumes the dates will always be valid i.e. the input will never be something like 66/14/2020.
        
        Complexity:
        Best Case Complexity: O(1)
        Worst Case Complexity: O(1)

        Justification:
        Best and Worst Case Complexity is O(1) as the function only contains slicing and arithmetic operations. The function
        also does not contain any loops, and the input is always assumed to be valid and 10 characters long.
        """
        if key[2] == "/" or key[2] == "-":
            DD = int(key[:2])
            MM = int(key[3:5])
            YYYY = int(key[6:])
        else:
            YYYY = int(key[:4])
            MM = int(key[5:7])
            DD = int(key[8:])

        days_since_1970 = (date(YYYY, MM, DD) - date(1970, 1, 1)).days
        hash_key = days_since_1970 % self.table_size

        return hash_key