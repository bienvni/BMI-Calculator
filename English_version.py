class BMI:
    def __init__(self, weight_kg, height_m):
        self.weight = weight_kg
        self.height = height_m
        self._validate_data()
    
    def _validate_data(self):
        if self.weight <= 0 or self.height <= 0:
            raise ValueError("Weight and height must be greater than 0")
    
    def calculate(self):
        """Calculate BMI: weight / height²"""
        return round(self.weight / (self.height ** 2), 2)
    
    def category(self):
        """Return the WHO category"""
        bmi = self.calculate()
        
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 25:
            return "Normal weight"
        elif 25 <= bmi < 30:
            return "Overweight"
        else:
            return "Obesity"
    
    def display_result(self):
        bmi = self.calculate()
        cat = self.category()
        print(f"BMI: {bmi}")
        print(f"Category: {cat}")
        return {"bmi": bmi, "category": cat}

# Usage
if __name__ == "__main__":
    try:
        weight = float(input("Weight in kg: "))
        height = float(input("Height in meters: "))
        
        person = BMI(weight, height)
        person.display_result()
        
    except ValueError as e:
        print(f"Error: {e}")
    finally:
           print("\n\n     programmed by bienvni keba")

