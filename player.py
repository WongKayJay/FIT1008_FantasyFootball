from __future__ import annotations
from enums import PlayerPosition

from lazy_double_table import LazyDoubleTable   # Import the LazyDoubleTable class from lazy_double_table.py

# Do not change the import statement below
# If you need more modules and classes from datetime, do not use
# separate import statements. Use them from datetime like this:
# datetime.datetime, or datetime.date, etc.
import datetime


class Player:

    def __init__(self, name: str, position: PlayerPosition, age: int) -> None:
        """
        Constructor for the Player class

        Args:
            name (str): The name of the player
            position (PlayerPosition): The position of the player
            age (int): The age of the player

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        self.name = name
        self.birth_year = datetime.datetime.now().year - age
        self.position = position
        self.goals = 0
        self.stats = LazyDoubleTable()

    def reset_stats(self) -> None:
        """
        Reset the stats of the player.
        
        This doesn't delete the existing stats, but resets them to 0.
        I.e. all stats that were previously set should still be available, with a value of 0.

        Complexity:
            Best Case Complexity: O(n) where n is the number of statistics in self.stats
            Worst Case Complexity: O(n) where n is the number of statistics in self.stats

        Justification:
            Best and Worst Case Complexity is O(n) as the function iterates through all the statistics and resets them all to 0
        """
        stat_keys = self.stats.keys()
        for stat in stat_keys:
            self.stats[stat] = 0

    def __setitem__(self, statistic: str, value: int) -> None:
        """
        Set the given value for the given statistic for the player.

        Args:
            statistic (string): The key of the stat
            value (int): The value of the stat

        Complexity:
            Best Case Complexity: O(k) where k is the length of the key
            Worst Case Complexity: O(n * k) where n is the size of the table and k is the length of the key

        Justification:
            Best Case Complexity is O(k) as we are using LazyDoubleHash as the datastructure for the attribute hence why the complexities
            are the same. Basically this setitem is the same as LazyDoubleHash's. (Please refer to lazy_double_table for more info)
            Worst Case Complexity is O(n * k) as we are still using LazyDoubleHash but this time, there is a rehash
        """
        self.stats[statistic] = value

    def __getitem__(self, statistic: str) -> int:
        """
        Get the value of the player's stat based on the passed key.

        Args:
            statistic (str): The key of the stat

        Returns:
            int: The value of the stat

        Complexity:
            Best Case Complexity: O(k) where k is the length of the key
            Worst Case Complexity: O(k + n) where k is the length of the key and n is the size of the table

        Justification:
            Best Case Complexity is O(k) as this function is essentially hashy_probe's getitem
            Worst Case Complexity is O(k + n) as the reasoning is still the same as above. (Please refer to the hashy probe in lazy_double_table for more info)
            Reprobe has to have happened as well due to the lack of key found or cannot insert key.
        """
        return self.stats[statistic]
            
    def get_age(self) -> int:
        """
        Get the age of the player

        Returns:
            int: The age of the player

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        current_age = datetime.datetime.now().year - self.birth_year
        return current_age

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the player object.

        Complexity Analysis not required.
        """
        return "...String Representation of Player..."

    def __repr__(self) -> str:
        """ String representation of the Player object.
        Useful for debugging or when the Player is held in another data structure.
        """
        return str(self)
