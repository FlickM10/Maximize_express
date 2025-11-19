# Maximize Expression of Three Elements

## 📝 Description

This Python script solves the problem of maximizing the value of the expression $a + b - c$, where $a$, $b$, and $c$ are three distinct elements chosen from a given integer or floating-point array, `nums`.

### Methodology

To achieve the maximum possible value for $a + b - c$, the following selection strategy is used:

1.  **Maximize the Positive Terms ($a + b$):** The two elements selected for $a$ and $b$ must be the **two largest** values in the array.
2.  **Minimize the Subtracted Term ($-c$):** The element selected for $c$ must be the **smallest** value in the array (the most negative or least positive).

### Code Logic

The solution implemented leverages sorting for efficiency and clarity:

1.  The input array `nums` is **sorted** in ascending order.
2.  The two largest values are retrieved from the end of the sorted array ($\text{nums}[n-1]$ and $\text{nums}[n-2]$).
3.  The smallest value is retrieved from the beginning of the sorted array ($\text{nums}[0]$).
4.  The final result is calculated as: $a + b - c$.

### Example Execution

For the provided input array `nums = [1, -5, 4, 3, 1/7, 9, -7]`:

* **Sorted Array:** $[-7, -5, 0.142..., 1, 3, 4, 9]$
* **$a$ (Largest):** 9
* **$b$ (Second Largest):** 4
* **$c$ (Smallest):** -7
* **Result:** $9 + 4 - (-7) = 13 + 7 = 20$
