from functions.get_files_info import get_files_info
test1 = get_files_info("calculator", ".")
test2 = get_files_info("calculator", "pkg")
test3 = get_files_info("calculator", "/bin")
test4 = get_files_info("calculator", "../")

print(f"Result for current directory:\n{test1}")
print(f"Result for current directory:\n{test2}")
print(f"Result for current directory:\n{test3}")
print(f"Result for current directory:\n{test4}")
