# Unit 05 – Object-Oriented Programming

**Goal:** Understand how classes define objects that combine data and behaviour.

- A **class** is a blueprint; an **object** is an instance.
- An **attribute** stores data associated with an object.
- A **method** is a function defined inside a class.
- `__init__` initialises a new object; `self` refers to the current instance.
- Inheritance allows a class to reuse or extend another class.
- Polymorphism lets different objects respond to the same method call in their own way.

![Class and object](../assets/diagrams/class-object.svg)

## Example files

| File | What it demonstrates |
|---|---|
| `flight_capacity_class.py` | Objects, attributes, methods, capacity checks |
| `bank_account_class.py` | Encapsulation and a balance property |
| `hat_class_method.py` | Class attributes and class methods |
| `animal_inheritance.py` | Parent and child classes |
| `animal_inheritance_super.py` | Calling a parent implementation with super() |
| `multiple_inheritance.py` | Inheriting from multiple parents |
| `polymorphism_animals.py` | Same method name, different behaviour |
| `polymorphism_overrides.py` | Method overriding |
| `student_properties.py` | Properties and validation |
| `student_classmethod.py` | Alternative class constructor |
| `student_tuple_incomplete.py` | Early tuple-based exercise; inspect before running |
| `wizard_inheritance_experiment.py` | Unfinished inheritance experiment |
| `vault_operator_experiment.py` | Unfinished operator-overloading experiment |

## Practice

Create a `Book` class with title, author, and page count. Add a readable description method, reject an empty title, and create an `EBook` child class with a file size.

Some files are exploratory drafts and are marked incomplete. Do not assume every experiment is a correct final implementation; identify issues, test, and improve them.
