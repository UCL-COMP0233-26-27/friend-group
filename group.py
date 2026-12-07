"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...


"""An example of how to represent a group of acquaintances in Python."""
import json 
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


# Save the group data to a JSON file
with open("group.json", "w") as file:
    json.dump(my_group, file, indent=4)

print("Group data saved successfully!")


# Read the data from the JSON file
with open("group.json", "r") as file:
    loaded_group = json.load(file)

print("Group data loaded successfully!")


# Check whether the loaded data is identical
if loaded_group == my_group:
    print("The loaded data is identical to the original!")
else:
    print("The loaded data is different!")




