# Valid Palindrome

Given a string **s**, determine if it is a palindrome, considering only alphanumeric characters and ignoring cases.

#### Example 1:
```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: After removing non-alphanumeric characters, it is "amanaplanacanalpanama" which is a palindrome.
```
#### Example 2:
```
Input: s = "race a car"
Output: false
Explanation: After removing non-alphanumeric characters, it is "raceacar" which is not a palindrome.
```
#### Example 3:
```
Input: s = " "
Output: true
Explanation: After removing non-alphanumeric characters, it is "" which is an empty string. Since an empty string reads the same forward and backward, it is a palindrome.
```
### Constraints:
* `1 <= s.length <= 2 * 10^5`
* `s` consists only of printable ASCII characters.