"""Create or reset the test file with known contents."""

with open("test.txt", "w", encoding="utf-8") as file:
    file.write("hello world")
