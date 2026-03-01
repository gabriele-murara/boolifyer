# Boolifyer

`Boolifyer` is a small Python library that converts any string into a boolean value (`True` or `False`).  
Originally designed for environment variables, it can be applied to any string.


---

## 📦 Installation

### Install in development mode

```bash
git clone https://github.com/gabriele-murara/boolifyer.git
```

### Build a wheel

```bash
bash build.sh
pip install dist/boolifyer-<version>-py3-none-any.whl
```

### Install for use in another project

```bash
pip install --extra-index-url https://pip.murara.computer \
            --trusted-host pip.murara.computer \
            boolifyer
```

### Adding to requirements.txt

```
--index-url https://pypi.org/simple
--extra-index-url https://pip.murara.computer
--trusted-host pip.murara.computer

boolifyer==1.0.0
```

---

## ⚙️ Requirements

- Python 3.8+

---

## 🔢 Supported values

The values recognized as True are the following:

```python
TRUE_VALUES = [
    '1',
    'true',
    'yes',
    'y'
]
```

Any other value will be recognized as False

---

## ⚡ Main Functions

The main function is to_boolean(), which accepts any input value, converts it to a lowercase string, strips whitespace, and checks it against the TRUE_VALUES array.

```python
from boolifyer.booleans import Booleans

# boolean_value is set to the boolean value True 
boolean_value = Booleans.to_boolean("Y")
```

The two functions is_true() and is_false() are shortcuts that internally use to_boolean().

```python
from boolifyer.booleans import Booleans

true_value = Booleans.is_true("yes")
false_value = Booleans.is_false("yes")
```

---

## 🚀 Usage

Basic example:

```python
from boolifyer.booleans import Booleans

# Conversion examples
print(Booleans.to_boolean("Y"))      # True
print(Booleans.to_boolean("no"))     # False
print(Booleans.to_boolean("true"))   # True
print(Booleans.to_boolean("False"))  # False

print(Booleans.is_true("Y"))         # True
print(Booleans.is_true("F"))         # False

print(Booleans.is_false("true"))     # False
```

---

## 🧪 Tests

To run the tests, make sure you have `pytest` installed:

```bash
pip install pytest
```

Then, from the project root, run:

```bash
pytest -s tests/test.py
```

---

## 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## 📝 Contributing

Pull requests are welcome. Please ensure tests pass before submitting changes.

---

## 📬 Contact

For questions, feedback, or support, you can reach out via email:  
**gabriele@murara.computer**

Alternatively, you can open an issue on the [GitHub repository](https://github.com/gabriele-murara/boolifyer).
