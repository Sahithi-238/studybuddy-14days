# Day 3: Model comparison

## Prompts

- P1: Explain recursion to a first-year student in under 100 words.
- P2: A train travels 180 km in 2.5 hours. How far does it go in 4 hours at the same speed? Show the steps.
- P3: Write 3 multiple-choice questions on photosynthesis, with an answer key.

## Results

| Model | P1 time / score | P2 time / score | P3 time / score | Avg time | Avg score |
|---|---|---|---|---|---|
| Groq large (`openai/gpt-oss-120b`) | 1.61s / 4 | 0.91s / 5 | 1.12s / 5 | 1.21s | 4.7 |
| Groq small (`openai/gpt-oss-20b`) | 1.56s / 4 | 0.93s / 5 | 1.03s / 5 | 1.17s | 4.7 |
| Ollama local (`llama3.2`) | 11.14s / 2 | 15.00s / 5 | 16.01s / 4 | 14.05s | 3.7 |

## My pick for StudyBuddy

**`openai/gpt-oss-20b` on Groq.** It matched the 120B model's score in this small test, was about as fast and costs less per token. Ollama is my offline option, but it was much slower and weaker at explaining recursion.

## Answers

### Groq large, P1

Recursion is a way for a function to solve a problem by calling **itself** with a smaller, simpler version of that same problem. Think of a set of Russian nesting dolls: each doll contains a smaller one until you reach the tiniest doll that can’t be opened. In code, you write two parts:

1. **Base case** – the simplest situation that stops the calls (the tiniest doll).  
2. **Recursive step** – the function calls itself with a reduced input, moving toward the base case.

Example (factorial):  

```python
def fact(n):
    if n == 0:          # base case
        return 1
    return n * fact(n-1)   # recursive step
```

Each call multiplies `n` by the factorial of `n‑1` until `n` reaches 0. This self‑referencing process is recursion.

### Groq large, P2

**Step 1: Find the train’s speed**

The speed (average velocity) is the distance traveled divided by the time taken.

\[
\text{Speed} = \frac{\text{Distance}}{\text{Time}} = \frac{180\ \text{km}}{2.5\ \text{h}}
\]

To divide by a decimal, you can multiply numerator and denominator by 10:

\[
\frac{180}{2.5}= \frac{180 \times 10}{2.5 \times 10}= \frac{1800}{25}
\]

Now divide:

\[
\frac{1800}{25}=72\ \text{km/h}
\]

So the train’s constant speed is **72 km per hour**.

---

**Step 2: Use the speed to find the distance in 4 hours**

Distance traveled = speed × time.

\[
\text{Distance}_{4\text{h}} = 72\ \frac{\text{km}}{\text{h}} \times 4\ \text{h}= 288\ \text{km}
\]

---

### Answer
At the same speed, the train will travel **288 kilometers in 4 hours**.

### Groq large, P3

**Photosynthesis – Multiple‑Choice Questions**

| # | Question | Options |
|---|----------|---------|
| 1 | Which pigment primarily captures light energy for photosynthesis in most plants? | A. Carotene  <br> B. Chlorophyll a  <br> C. Xanthophyll  <br> D. Anthocyanin |
| 2 | In the light‑dependent reactions, water is split (photolysis). What are the two main products of this process? | A. O₂ and NADPH  <br> B. O₂ and ATP  <br> C. O₂ and H⁺ (protons)  <br> D. CO₂ and NADPH |
| 3 | The Calvin‑Benson cycle fixes carbon dioxide into an organic molecule. Which three‑carbon compound is the first stable product of this cycle? | A. Glucose  <br> B. Ribulose‑1,5‑bisphosphate (RuBP)  <br> C. Glyceraldehyde‑3‑phosphate (G3P)  <br> D. 3‑Phosphoglycerate (3‑PGA) |

---

### Answer Key
1. **B** – Chlorophyll a is the primary pigment that absorbs light energy for photosynthesis.  
2. **C** – Photolysis of water yields molecular oxygen (O₂) and protons (H⁺); the electrons are transferred to NADP⁺ to form NADPH.  
3. **D** – The first stable three‑carbon product after CO₂ fixation is 3‑phosphoglycerate (3‑PGA).

### Groq small, P1

Recursion is a way for a function to call itself to solve a problem.  
It breaks a big task into smaller, similar tasks until a simple base case is reached.  
Example: factorial of n (n!):  
```
fact(n) = n × fact(n‑1)   (base: fact(0)=1)
```
The function keeps calling itself with a smaller n until it hits 0, then returns up the chain. This self‑referencing pattern is recursion.

### Groq small, P2

**Step 1: Find the train’s speed**

\[
\text{Speed} = \frac{\text{Distance}}{\text{Time}}
\]

\[
\text{Speed} = \frac{180\ \text{km}}{2.5\ \text{h}}
\]

Divide 180 by 2.5:

\[
180 \div 2.5 = 72
\]

\[
\boxed{\text{Speed} = 72\ \text{km/h}}
\]

---

**Step 2: Use that speed to find the distance in 4 hours**

\[
\text{Distance} = \text{Speed} \times \text{Time}
\]

\[
\text{Distance} = 72\ \text{km/h} \times 4\ \text{h}
\]

Multiply:

\[
72 \times 4 = 288
\]

\[
\boxed{\text{Distance} = 288\ \text{km}}
\]

---

**Answer:** The train travels **288 km** in 4 hours at the same speed.

### Groq small, P3

**Multiple‑Choice Questions – Photosynthesis**

1. **Which of the following is the primary pigment responsible for capturing light energy in the chloroplast?**  
   A) Chlorophyll b  
   B) Carotene  
   C) Chlorophyll a  
   D) Xanthophyll  

2. **During the light‑dependent reactions of photosynthesis, which molecule is produced as a by‑product?**  
   A) Glucose  
   B) Oxygen  
   C) Carbon dioxide  
   D) ATP  

3. **The Calvin cycle takes place in which part of the chloroplast?**  
   A) Thylakoid membrane  
   B) Stroma  
   C) Outer envelope  
   D) Inner envelope  

---

### Answer Key
1. **C** – Chlorophyll a is the main light‑absorbing pigment.  
2. **B** – Oxygen is released when water is split during the light reactions.  
3. **B** – The Calvin cycle (dark reactions) occurs in the stroma.

### Ollama local, P1

Recursion is a programming concept where a function calls itself. Imagine you're trying to reach a book on a high shelf. You can ask a friend to pass you a stool, and then you use the stool to reach the book. Now, you can ask your friend to pass you the stool again, so you can reach the stool, and so on. The function is like the stool, and it keeps calling itself until it reaches the desired result. This helps solve problems that have a repeating pattern, like finding a pattern in a list or tree.

### Ollama local, P2

To solve this problem, we need to find the speed of the train and then use it to calculate the distance it travels in 4 hours.

Step 1: Find the speed of the train

Speed = Distance / Time
Distance = 180 km
Time = 2.5 hours

Speed = 180 km / 2.5 hours
Speed = 72 km/h

Step 2: Use the speed to find the distance traveled in 4 hours

Distance = Speed x Time
Speed = 72 km/h
Time = 4 hours

Distance = 72 km/h x 4 hours
Distance = 288 km

Therefore, the train travels 288 km in 4 hours at the same speed.

### Ollama local, P3

Here are three multiple-choice questions on photosynthesis:

Question 1: What is the primary source of energy for photosynthesis?

A) Glucose
B) Water
C) Light energy
D) Carbon dioxide

Question 2: Which of the following is a byproduct of photosynthesis?

A) Oxygen
B) Carbon dioxide
C) Glucose
D) Water

Question 3: What is the role of chlorophyll in photosynthesis?

A) To absorb light energy
B) To release oxygen
C) To convert water into glucose
D) To break down glucose

Answer Key:

1. C) Light energy
2. A) Oxygen
3. A) To absorb light energy
