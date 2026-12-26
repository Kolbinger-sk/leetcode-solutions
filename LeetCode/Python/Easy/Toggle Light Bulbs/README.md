# 📝 Toggle Light Bulbs (LeetCode)

🔗 [Problem Link](https://leetcode.com/problems/toggle-light-bulbs/?envType=daily-question&envId=2026-12-26)

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Language](https://img.shields.io/badge/Language-Python-blue)

### 💡 Tags
No tags found

### 🚀 Performance
- **Runtime:** N/A
- **Memory:** N/A

---

### 📜 Problem Description

Gegeben ist ein Array  `bulbs` von ganzen Zahlen zwischen 1 und 100.

Es gibt 100 Glühbirnen, die von 1 bis 100 nummeriert sind. Alle sind anfangs ausgeschaltet.

Für jedes Element  `bulbs[i]` im Array  `bulbs` :

	
- Falls die Glühbirne ausgeschaltet ist, schalten Sie sie ein. `bulbs[i]th`
	
- Ansonsten schalten Sie es aus.

Gibt eine Liste von ganzen Zahlen zurück, die die am Ende leuchtenden Glühbirnen angeben,  **sortiert**  in  **aufsteigender**  Reihenfolge. Falls keine Glühbirne leuchtet, gibt die Liste eine leere Liste zurück.

**Beispiel 1:**

**Eingabe:**  Glühbirnen = [10, 30, 20, 10]

**Ausgabe:**  [20,30]

**Erklärung:**

	
- Die Glühbirne ist momentan aus. Wir schalten sie ein. `bulbs[0] = 10th`
	
- Die Glühbirne ist momentan aus. Wir schalten sie ein. `bulbs[1] = 30th`
	
- Die Glühbirne ist momentan aus. Wir schalten sie ein. `bulbs[2] = 20th`
	
- Die Glühbirne ist an. Wir schalten sie aus. `bulbs[3] = 10th`
	
- Am Ende leuchten die 20. und die 30. Glühbirne .

**Beispiel 2:**

**Eingabe:**  Glühbirnen = [100,100]

**Ausgabe:**  []

**Erklärung:**

	
- Die Glühbirne ist momentan aus. Wir schalten sie ein. `bulbs[0] = 100th`
	
- Die Glühbirne ist an. Wir schalten sie aus. `bulbs[1] = 100th`
	
- Am Ende geht keine Glühbirne an.

**Einschränkungen:**

	
- `1 <= bulbs.length <= 100`
	
- `1 <= bulbs[i] <= 100`