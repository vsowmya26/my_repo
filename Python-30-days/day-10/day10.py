# What is a Python module?
# Python Module - .py python file with reusable  code as functions, variable, classes .which can be imported in other files 

# What is the difference between import module and from module import function?
# import module -  import an entire module use import we need to mention module_name.function_name() while calling
# from module - import one or more only needed function to the file , we can cal teh funtion directly without prefixing the module name

# Why do we use aliases with as?
# Alsias can be useful to shorter the module name

# What is the purpose of if __name__ == "__main__":?
# To test the module without needing it to import in another file for testing

# What happens when you import a Python module? Does the entire module execute?
# When a Python module is imported for the first time in a process, Python executes its top-level statements and definitions. Function bodies execute only when called. The if __name__ == "__main__": block executes only when that file is run as the main program.

# Remember these three rules:
# - On import: Python executes top-level statements and function/class definitions in the module.
# - On function call: The function body executes.
# - Main guard: The code inside if __name__ == "__main__": executes only when that file is run directly, not when imported.