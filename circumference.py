import math
print(f"Welcome to the Circumference Calculator. The formula to calculate   the circumference is 2 x π x r where π is {math.pi} and r is your radius.")
def circumference(radius):
    return 2*math.pi*radius
radius = int(input("Enter the radius of your circle of you circle :   "))
print(f"Circumference: {circumference(radius)}")
