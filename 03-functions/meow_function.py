def meow(n: int) -> str:
    """"
    meows n times.
    :param n: number of times to meow
    :type n: int
    :raise TypeError: if n is not an int
    :return: A string of n meows, one per line
    :rtype: str
    """
    return "meow\n" * n


number: int = int(input("enter a number: "))
meows: str = meow(number)
print(meows, end="")