class PrimeFilter:
    def __init__(self, numbers):
        self.numbers = numbers

    def is_prime(self, n):
        if n < 2:
            return False
        for i in range(2, int(n//2) + 1):
            if n % i == 0:
                return False
        return True

    def prime(self):
        return list(filter(lambda x: self.is_prime(x), self.numbers))


num = [1, 2, 3, 4, 5, 6]
prime_filter = PrimeFilter(num)
prime_numbers = prime_filter.prime()

print("Prime numbers:", prime_numbers)