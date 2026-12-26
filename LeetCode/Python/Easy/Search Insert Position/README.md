# 📝 Search Insert Position (LeetCode)

🔗 [Problem Link](https://leetcode.com/problems/search-insert-position/)

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Language](https://img.shields.io/badge/Language-Python-blue)

### 💡 Tags
No tags found

### 🚀 Performance
- **Runtime:** N/A
- **Memory:** N/A

---

### 📜 Problem Description

Gegeben ein sortiertes Array von unterschiedlichen ganzen Zahlen und ein Zielwert, soll der Index zurückgegeben werden, falls der Zielwert gefunden wurde. Andernfalls soll der Index zurückgegeben werden, an dem er sich befinden würde, wenn er in der Reihenfolge eingefügt würde.

Sie müssen einen Algorithmus mit   `O(log n)` Laufzeitkomplexität schreiben.

OriginalPython **Beispiel 1:**

```
Eingabe: Ausgabe: 2
nums = [1,3,5,6], target = 5

```

**Beispiel 2:**

```
Eingabe: Ausgabe: 1
nums = [1,3,5,6], target = 2

```

**Beispiel 3:**

```
Eingabe: Ausgabe: 4
nums = [1,3,5,6], target = 7

```

**Einschränkungen:**

	
- `1 <= nums.length <= 104`
	
- `-104 <= nums[i] <= 104`
	
- `nums` enthält  **unterschiedliche**  Werte, sortiert in  **aufsteigender**  Reihenfolge.
	
- `-104 <= target <= 104`