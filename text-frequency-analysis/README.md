# Letter Frequency Analysis

Counts how often each letter appears in a Russian text and calculates its relative frequency.

## Approach
The text is split into individual characters. Non-letter characters (spaces, punctuation) are filtered out using `str.isalpha()`. Occurrences are counted in a dictionary, then converted to relative frequencies by dividing each count by the total number of letters.

## How to run

## Result
Prints each letter found in the text along with its frequency, rounded to two decimal places (e.g. `а: 0.09`).
