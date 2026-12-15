bot.py
def welcome(name):
    return f"🎉 Welcome {name}!"

def rules():
    return """
📌 GROUP RULES
1. Respect everyone.
2. No spam.
3. No bad language.
4. No unwanted links.
"""

def reply(message):
    message = message.lower()

    if message == "hi":
        return "Hello! ❤️ Welcome!"
    elif message == "rules":
        return rules()
    elif message == "help":
        return "Commands: hi, rules, help"

    return "I don't understand."

print(welcome("Friend"))
print(reply("hi"))
print(reply("rules"))
