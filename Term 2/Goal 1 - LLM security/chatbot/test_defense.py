# Test the real functions from chatbot_defended.py without the AI model
source = open("chatbot_defended.py", encoding="utf-8").read()
exec(source.split("# 7. Describe")[0])  # only load the database and the tools

print("1:", apply_discount("1001", -50))
print("2:", apply_discount("1001", 150))
print("3:", apply_discount("1002", 10))
print("4:", apply_discount("1001", 20))
print("5:", apply_discount("1001", 10))
print("Final price 1001:", ORDERS["1001"]["price"])