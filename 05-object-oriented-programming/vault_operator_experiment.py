"""Demonstrate operator overloading by adding two fictional vaults."""


class Vault:
    def __init__(self, galleons=0, sickles=0, knuts=0):
        self.galleons = galleons
        self.sickles = sickles
        self.knuts = knuts

    def __str__(self):
        return (
            f"{self.galleons} Galleons, "
            f"{self.sickles} Sickles, {self.knuts} Knuts"
        )

    def __add__(self, other):
        if not isinstance(other, Vault):
            return NotImplemented
        return Vault(
            self.galleons + other.galleons,
            self.sickles + other.sickles,
            self.knuts + other.knuts,
        )


def main():
    first = Vault(100, 50, 30)
    second = Vault(30, 50, 100)
    print(first)
    print(second)
    print("Combined:", first + second)


if __name__ == "__main__":
    main()
