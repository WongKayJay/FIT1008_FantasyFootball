from __future__ import annotations
from math import ceil

from data_structures.referential_array import ArrayR
from data_structures.abstract_hash_table import HashTable
from typing import TypeVar


V = TypeVar('V')

# Sentinel for Lazy Deletion
DELETEDITEM = object()

class LazyDoubleTable(HashTable[str, V]):
    """
    Lazy Double Table uses double hashing to resolve collisions, and implements lazy deletion.

    Feel free to check out the implementation of the LinearProbeTable class if you need to remind
    yourself how to implement the methods of this class.

    Type Arguments:
        - V: Value Type.
    """
    
    # No test case should exceed 1 million entries.
    TABLE_SIZES = (5, 13, 29, 53, 97, 193, 389, 769, 1543, 3079, 6151, 12289, 24593, 49157, 98317, 196613, 393241, 786433, 1572869)
    HASH_BASE = 31

    def __init__(self, sizes = None) -> None:
        """
        No complexity analysis is required for this function.
        Do not make any changes to this function.
        """
        if sizes is not None:
            self.TABLE_SIZES = sizes

        self.__size_index = 0
        self.__array: ArrayR[tuple[str, V]] = ArrayR(self.TABLE_SIZES[self.__size_index])
        self.__length = 0
    
    @property
    def table_size(self) -> int:
        return len(self.__array)

    def __len__(self) -> int:
        """
        Returns the number of elements in the hash table
        """
        return self.__length

    def keys(self) -> ArrayR[str]:
        """
        Returns all keys in the hash table.
        :complexity: O(N) where N is the table size.
        """
        res = ArrayR(self.__length)
        i = 0
        for x in range(self.table_size):
            if self.__array[x] is not None and self.__array[x] is not DELETEDITEM:
                res[i] = self.__array[x][0]
                i += 1
        return res

    def values(self) -> ArrayR[V]:
        """
        Returns all values in the hash table.

        :complexity: O(N) where N is the table size.
        """
        res = ArrayR(self.__length)
        i = 0
        for x in range(self.table_size):
            if self.__array[x] is not None:
                res[i] = self.__array[x][1]
                i += 1
        return res

    def __contains__(self, key: str) -> bool:
        """
        Checks to see if the given key is in the Hash Table

        :complexity: See __getitem__.
        """
        try:
            _ = self[key]
        except KeyError:
            return False
        else:
            return True

    def __getitem__(self, key: str) -> V:
        """
        Get the value at a certain key

        :complexity: See hashy probe.
        :raises KeyError: when the key doesn't exist.
        """
        position = self.__hashy_probe(key, False)
        return self.__array[position][1]
    
    def is_empty(self) -> bool:
        return self.__length == 0
    
    def __str__(self) -> str:
        """
        Returns all they key/value pairs in our hash table (no particular
        order).
        """
        result = ""
        for item in self.__array:
            if item is not None:
                (key, value) = item
                result += "(" + str(key) + "," + str(value) + ")\n"
        return result

    def hash(self, key: str) -> int:
        """
        Hash a key for insert/retrieve/update into the hashtable.
        :complexity: O(len(key))
        """
        value = 0
        a = 31415
        for char in key:
            value = (ord(char) + a * value) % self.table_size
            a = a * self.HASH_BASE % (self.table_size - 1)
        return value

    def hash2(self, key: str) -> int:
        """
        Used to determine the step size for our hash table.

        Complexity:
            Best Case Complexity: O(k) where k is the length of the key
            Worst Case Complexity: O(k) where k is the length of the key

        Justification:
            Best Case and Worst Case Complexity is O(k) as the function contains a loop that iterates through each character in a key to create a hash value 
            for the step size with constant time operations. 
        """
        prime = 3
        a = 314159
        for char in key:
            step_size = (ord(char) + a * prime) % (self.table_size - 1)
            a = a * self.HASH_BASE % (self.table_size - 1)

        if step_size == 0:  # Step can't be 0
            step_size += 1
        elif self.table_size % 2 == 0 and step_size % 2 == 0:   # To make sure they are coprime
            step_size -= 1

        return step_size
    
    def __hashy_probe(self, key: str, is_insert: bool) -> int:
        """
        Find the correct position for this key in the hash table using hashy probing.

        Raises:
            KeyError: When the key is not in the table, but is_insert is False.
            RuntimeError: When a table is full and cannot be inserted.

        Complexity:
            Best Case Complexity: O(k) where k is the length of the key
            Worst Case Complexity: O(k + n) where k is the length of the key and n is the size of the table

        Justification:
            Best Case Complexity is O(k) when the first position is found to be empty/deleted and the key can be inserted immediately (after both hashes)
            Worst Case Complexity is O(k + n) when the key is not found or cannot be inserted so it has to probe again until it finds an empty or deleted spot (after both hashes)

        """
        position = self.hash(key)
        step = self.hash2(key)
        first_deleted = None

        for _ in range(self.table_size):
            current_pos = self.__array[position]
            if current_pos is None:
                if is_insert:
                    if first_deleted is not None:
                        return first_deleted
                    else:
                        return position
                else:
                    raise KeyError(key)

            elif current_pos is DELETEDITEM:
                if is_insert and first_deleted is None:
                    first_deleted = position
            elif current_pos[0] == key:
                return position
            position = (position + step) % self.table_size

        if is_insert:
            if first_deleted is not None:
                return first_deleted
            raise RuntimeError("Table is full")
        else:
            raise KeyError(key)
    
    def __setitem__(self, key: str, data: V) -> None:
        """
        Set a (key, value) pair in our hash table.

        Remember! This is where you will need to call __rehash if the table is full!
        
        Complexity:
            Best Case Complexity: O(k) where k is the length of the key
            Worst Case Complexity: O(n * k) where n is the size of the table and k is the length of the key

        Justification:
            Best Case is O(k) when the first position is found to be empty/deleted and the key can be inserted immediately if the position is empty or is DELETEDITEM, with no rehashing
            Worst Case is O(n * k) when the load factor exceeds 2/3 so rehash is called whereby it creates a new table with a larger size and transfers all the elements from the old table
            to the new table. Even without rehashing, it will be O(k + n) as it will need to probe again until an empty or deleted spot is found but this is dominated by the rehash.
        """
        position = self.__hashy_probe(key, True)
        if self.__array[position] is None or self.__array[position] is DELETEDITEM:
            self.__array[position] = (key, data)
            self.__length += 1
        else:
            self.__array[position] = (key, data)    # Updates value of existing key

        if self.__length/self.table_size >= 2/3:
            self.__rehash()

    def __delitem__(self, key: str) -> None:
        """
        Deletes a (key, value) pair in our hash table.

        Complexity:
            Best Case Complexity: O(k) where k is the length of the key
            Worst Case Complexity: O(k + n) where k is the length of the key and n is the size of the table

        Justification:
            Best Case Complexity is O(k) as it utilises hashy probe to find the position of the key and delete it in constant time if the position is not DELETEDITEM
            and the positions' keys equal. No rehash will be called.
            Worst Case Complexity is O(k + n) as it also utilises hashy probe to attempt to find the position of the key but was unable to so it had to probe again until it found the key's position.
            It will then label that position as DELETEDITEM and decrement the length of the table by 1 if the position was originally not DELETEDITEM and the keys equal (for the position), which are
            O(1).
        """
        position = self.__hashy_probe(key, False)
        if self.__array[position] is not DELETEDITEM and self.__array[position][0] == key:
            self.__array[position] = DELETEDITEM
            self.__length -= 1

    def __rehash(self) -> None:
        """
        Need to resize table and reinsert all values

        Complexity:
            Best Case Complexity: O(n * k) where n is the number of elements in the old ArrayR table and k is the length of the key
            Worst Case Complexity: O(n * k) where n is the number of elements in the old ArrayR table and k is the length of the key

        Justification:
            Best Case and Worst Case Complexity is O(n * k) as the function will need to iterate through the old table to transfer all the elements to the newly created
            ArrayR table with a new size, then rehashes each element to find the new position in the new table.
        """
        self.__size_index += 1
        if self.__size_index == len(self.TABLE_SIZES):
            raise RuntimeError("Table size limit")
        
        old_table = self.__array
        new_tablesize = self.TABLE_SIZES[self.__size_index]
        self.__array = ArrayR(new_tablesize)
        self.__length = 0

        for item in old_table:
            if item is not None and item is not DELETEDITEM:
                self.__setitem__(item[0], item[1])
                