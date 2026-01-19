import sys

def leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(year, "is a Leap Year")
    else:
        print(year, "is not a Leap Year")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        leap_year(int(sys.argv[1]))
    else:
        print("Run: python leapyear.py <year>")
