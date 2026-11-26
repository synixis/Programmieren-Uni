"""Demo showcase for module imports: module c

The goal of this demo is to show that you can use any module/file as an
entrypoint. The entrypoint module gets "__main__" for the __name__
while the imported modules have each their own names aligning with file
name. This makes it possible to only run some code if you start a
module, not if you're importing it from somewhere.

"Namespaces are one honking great idea -- let's do more of those!"
(Tim Peters - PEP 20, RIP [July 2026])
"""

lazy import module_a
lazy import module_b


def show_my_namespace_name() -> str:
    """Print out the module namespace name"""
    return __name__


def doing_something_important_1() -> None:
    """Something belonging semantically to module c"""
    print("Doing something important 1 (c)")


def doing_something_important_2() -> None:
    """Something belonging semantically to module c"""
    print("Doing something important 2 (c)")


print(
    "Module C: I would not be printed running other modules "
    "as entrypoint if I would be under if __name__ == '__main__'."
)


if __name__ == "__main__":
    module_a_namespace_name = module_a.show_my_namespace_name()
    module_b_namespace_name = module_b.show_my_namespace_name()
    print("Module A namespace name is:", module_a_namespace_name)
    print("Module B namespace name is:", module_b_namespace_name)
    print("Module C namespace name is:", show_my_namespace_name())

