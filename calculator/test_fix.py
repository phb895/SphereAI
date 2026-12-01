from pkg.calculator import Calculator

calc = Calculator()

# Test the reported bug
result = calc.evaluate("3 + 7 * 2")
print(f"3 + 7 * 2 = {result}")
assert result == 17.0, f"Expected 17.0, got {result}"

# Test other cases
print(f"2 * 3 + 4 = {calc.evaluate('2 * 3 + 4')}")
assert calc.evaluate("2 * 3 + 4") == 10.0

print(f"10 - 2 * 3 = {calc.evaluate('10 - 2 * 3')}")
assert calc.evaluate("10 - 2 * 3") == 4.0

print(f"8 / 2 + 1 = {calc.evaluate('8 / 2 + 1')}")
assert calc.evaluate("8 / 2 + 1") == 5.0

print("All tests passed!")