class PrintString:
    def __init__(self):
        self.string=""
    def get_string(self):
        self.string = input("Enter a string: ")
        return self.string
    def print_string(self):
        print(self.string.upper())

my_string = PrintString()
my_string.get_string()
my_string.print_string()