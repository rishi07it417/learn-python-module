import calc
# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def main(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
    a = 5
    b = 6
    res = calc.add(a,b)
    print(res)
    res = calc.sub(a,b)
    print(res)
    res = calc.mul(a,b)
    print(res)
    res = calc.div(a,b)
    print(res)
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
