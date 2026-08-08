from memory.memory import Memory

memory = Memory()

memory.add({
    "type":"SYSTEM_STARTED"
})

memory.add({
    "type":"PERSON_ENTERED"
})

print(memory.latest())

print(memory.get_all())

memory.clear()

print(memory.get_all())