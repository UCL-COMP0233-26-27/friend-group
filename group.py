"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...


"""An example of how to represent a group of acquaintances in Python."""

my_group = {
    "people": {
        "Jill": {
            "age": 26,
            "job": "biologist"
        },
        "Zalika": {
            "age": 28,
            "job": "artist"
        },
        "John": {
            "age": 27,
            "job": "writer"
        },
        "Nash": {
            "age": 34,
            "job": "chef"
        }
    },

    "connections": [
        {
            "person1": "Jill",
            "relationship": "friend",
            "person2": "Zalika"
        },
        {
            "person1": "Jill",
            "relationship": "partner",
            "person2": "John"
        },
        {
            "person1": "Nash",
            "relationship": "cousin",
            "person2": "John"
        },
        {
            "person1": "Nash",
            "relationship": "landlord",
            "person2": "Zalika"
        }
    ]
}

print(my_group)



