Python Program to Illustrate Different Set Operations
Description
In Python, sets are unordered collections of unique elements. They are useful for eliminating duplicates and performing mathematical operations such as:

Union – Combines all unique elements from both sets.

Intersection – Finds common elements between sets.

Difference – Finds elements present in one set but not the other.

Symmetric Difference – Finds elements present in either set, but not in both.

This program demonstrates these set operations with two example sets E and N.

Python Code
python
Copy
Edit
# Program to illustrate different set operations in Python

# Define two sets
E = {0, 2, 4, 6, 8}
N = {1, 2, 3, 4, 5}

# Union
print("Union of E and N is", E | N)

# Intersection
print("Intersection of E and N is", E & N)

# Difference
print("Difference of E and N is", E - N)

# Symmetric Difference
print("Symmetric difference of E and N is", E ^ N)
Sample Output
mathematica
Copy
Edit
Union of E and N is {0, 1, 2, 3, 4, 5, 6, 8}
Intersection of E and N is {2, 4}
Difference of E and N is {0, 8, 6}
Symmetric difference of E and N is {0, 1, 3, 5, 6, 8}
