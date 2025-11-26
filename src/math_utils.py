def add(a: float, b: float) -> float:
    """返回 a + b。"""
    return a + b


def multiply(a: float, b: float) -> float:
    """返回 a * b。"""
    return a * b


def average(numbers: list[float]) -> float:
    """
    返回一组数字的平均值。
    如果列表为空，就抛出 ValueError。
    """
    if not numbers:
        raise ValueError("numbers 不能为空")
    return sum(numbers) / len(numbers)


def is_prime(n: int) -> bool:
    """
    判断一个整数是否是质数。
    约定：n <= 1 时返回 False。
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


if __name__ == "__main__":
    # 简单手动跑一下
    print("2 + 3 =", add(2, 3))
    print("average([1, 2, 3]) =", average([1, 2, 3]))
    print("is_prime(17) =", is_prime(17))
