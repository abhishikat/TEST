
# Thoughtful FDE — Package Sorting (Python)

### Objective
Classify packages into **STANDARD**, **SPECIAL**, or **REJECTED** based on size and mass.

- **Bulky**: volume ≥ 1,000,000 cm³ **or** any dimension ≥ 150 cm  
- **Heavy**: mass ≥ 20 kg  
- **Stacks**:
  - `REJECTED` if **both** bulky and heavy
  - `SPECIAL` if **either** bulky or heavy (but not both)
  - `STANDARD` otherwise

This solution includes:
- Type hints & docstrings
- Input validation (non-negative numeric inputs, bools rejected)
- At least one ternary operator (per the prompt)
- Unit tests (`unittest`)
- A tiny CLI for quick manual checks

---

## Run locally

```bash
cd thoughtful_fde
python3 -m unittest -v
# or quick demo
python3 sort_packages.py --width 100 --height 100 --length 100 --mass 10
```

### Examples
```bash
# STANDARD
python3 sort_packages.py --width 10 --height 10 --length 10 --mass 5

# SPECIAL (bulky by volume)
python3 sort_packages.py --width 100 --height 100 --length 100 --mass 10

# SPECIAL (heavy boundary)
python3 sort_packages.py --width 10 --height 10 --length 10 --mass 20

# REJECTED (both bulky and heavy)
python3 sort_packages.py --width 200 --height 10 --length 10 --mass 25
```
