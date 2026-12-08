def is_leap_year(y):
   if y % 400 == 0:
       return True
   if y % 100 == 0:
       return False
   return y % 4 == 0


Y = 2024


# for c in (0, 10, 20, 25, 35):
#     f = celsius_to_fahrenheit(c)
#     print(f"{c}C -> {f:.1f}F -> {describe_temp(c)}")

print(f"{Y} is leap year? {is_leap_year(Y)}")


for y in (1900, 2000, 2024, 2100):
    print(y, "leap" if is_leap_year(y) else "not leap")