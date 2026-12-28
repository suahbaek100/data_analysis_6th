message_a = "sdf"


def report(name, value, unit="도"):
    message = name + "." + str(value) + unit
    print(message)


report("압축기A", 75.3)
report("펌프1", 7.2, "bar")
