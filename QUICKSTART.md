# Cyanox Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Cyanox CLI (1 minute)
```bash
pip install cyanox-lang
```

### Step 2: Install VS Code Extension (1 minute)
1. Open VS Code
2. Go to Extensions (Ctrl+Shift+X)
3. Search: **Cyanox Syntax**
4. Click **Install**

### Step 3: Create Your First Program (2 minutes)
1. Create a file: `hello.cn`
2. Type this code:
```cyanox
write("Hello, Cyanox!")
speak("Welcome to Cyanox")
```

### Step 4: Run It! (1 minute)
**Option A - VS Code:**
- Open `hello.cn` in VS Code
- Press `Ctrl+Shift+R` or click Run button

**Option B - Terminal:**
```bash
cyanox hello.cn
```

---

## 📚 Learning Resources

### Basic Examples

**Example 1: Variables**
```cyanox
let name = "Alice"
let int age = 25
write(name)
write(age)
```

**Example 2: Math**
```cyanox
let int x = 10
let int y = 5
write(x + y)
write(x * y)
```

**Example 3: Functions**
```cyanox
def greet(name) = write("Hello, " + name)
greet("World")
```

**Example 4: Conditionals**
```cyanox
let int score = 85
if score >= 90 then write("A")
elif score >= 80 then write("B")
else write("C")
```

---

## 🎯 Language Reference

### Keywords
- `let` - Declare variable
- `int` - Integer type
- `def` - Define function
- `if`, `elif`, `else` - Conditionals
- `then` - Execute action
- `not` - Logical NOT

### Built-in Functions
- `write(value)` - Print to console
- `input(prompt)` - Get user input
- `speak(text)` - Text-to-speech

### Operators
- Arithmetic: `+`, `-`, `*`, `/`, `//`, `%`, `**`
- Comparison: `==`, `!=`, `<`, `<=`, `>`, `>=`
- Logical: `and`, `or`, `not`

### Comments
```cyanox
# This is a comment
```

---

## 🐛 Troubleshooting

**"cyanox: command not found"**
- Solution: Run `pip install cyanox-lang`

**".cn files don't have syntax highlighting"**
- Solution: Install "Cyanox Syntax" extension

**"Run button doesn't work in VS Code"**
- Solution: Make sure both cyanox-lang and extension are installed

**"speak() function not working"**
- Solution: Check your system volume, ensure pyttsx3 is installed

---

## 🚀 Next Steps

1. **Read Full Documentation**: Check `README.md`
2. **Run Tests**: Execute `cyanox test_comprehensive.cn`
3. **Join Community**: Report issues and share ideas!
4. **Create Projects**: Build cool Cyanox programs

---

## 📖 Full Documentation

For complete documentation including:
- Advanced features
- API reference
- Contribution guidelines
- Examples

See **README.md** in the project repository.

---

## 🎉 Welcome to Cyanox!

You're now ready to start coding! Have fun exploring the language.

Happy coding! 💜

---

**Version:** 0.1.0 Alpha 
**License:** MIT  
**Python:** 3.6+
