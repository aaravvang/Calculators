# Beginner Flask Form Calculators

This document contains detailed beginner-level Flask form calculator projects. Each project includes a brief description, input requirements, expected output, and hints to implement.

---

## 1. BMI Calculator

**Description:**  
Create a Flask application that calculates the Body Mass Index (BMI) for a user based on their weight and height.

**Input Form:**
- Weight (in kg)
- Height (in cm)

**Output:**
- BMI value
- BMI category:
  - Underweight (BMI < 18.5)
  - Normal (18.5 ≤ BMI < 24.9)
  - Overweight (25 ≤ BMI < 29.9)
  - Obese (BMI ≥ 30)

**Hints:**
- Convert height from cm to meters before calculation.
- Formula: `BMI = weight / (height_in_meters ** 2)`

---

## 2. Simple Interest Calculator

**Description:**  
Build a Flask app that calculates the simple interest on a principal amount.

**Input Form:**
- Principal amount (P)
- Rate of interest (R) in %
- Time (T) in years

**Output:**
- Simple Interest (SI)

**Formula:**  
- SI = (P * R * T) / 100


---

## 3. Age Calculator

**Description:**  
Create a form that calculates the age of a user from their date of birth.

**Input Form:**
- Date of Birth (YYYY-MM-DD)

**Output:**
- Age in years

**Hints:**
- Use Python's `datetime` module.
- Subtract birth year from current year, adjust for month/day.

---

## 4. Temperature Converter

**Description:**  
Build a temperature converter that converts between Celsius and Fahrenheit.

**Input Form:**
- Temperature value
- Unit (Celsius or Fahrenheit)

**Output:**
- Converted temperature in the other unit

**Formulas:**
- Celsius to Fahrenheit: `F = (C * 9/5) + 32`
- Fahrenheit to Celsius: `C = (F - 32) * 5/9`

---

## 5. Discount Calculator

**Description:**  
Create a form that calculates the discounted price of an item.

**Input Form:**
- Original Price
- Discount Percentage (%)

**Output:**
- Final price after discount

**Formula:**  
- Final Price = Original Price - (Original Price * Discount / 100)