# rpg-char

In this lab you will practice the basics of Python by building a small app that creates a character for an RPG adventure.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

1. You should have a function named create_character.
2. The function should accept, in order, a character name followed by three stats: strength, intelligence, and charisma.
3. The character name should be validated:
4. If the character name is not a string, the function should return The character name should be a string.
5. If the character name is an empty string, the function should return The character should have a name.
6. If the character name is longer than 10 characters, the function should return The character name is too long.
7. If the character name contains spaces, the function should return The character name should not contain spaces.
8. The stats should also be validated:
9. If one or more stats are not integers, the function should return All stats should be integers.
10. If one or more stats are less than 1, the function should return All stats should be no less than 1.
11. If one or more stats are more than 4, the function should return All stats should be no more than 4.
12. If the sum of all stats does not equal 7, the function should return The character should start with 7 points.
13. If all values pass the verification, the function should return a string with four lines:
14. The first line should contain the character name.
15. Lines 2-4 should start with the stat abbreviation, STR, INT, or CHA (in this order), then a space, and then a number of full dots (●) equal to the value of the stat, and a number of empty dots (○) to reach 10. Example: if the value of strength is 3, there must be 3 full dots followed by 7 empty dots. The dots are given in the editor.