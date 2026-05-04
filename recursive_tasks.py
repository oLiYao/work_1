"""
5 рекурсивных задач:
1) Reverse String
2) Swap Nodes in Pairs (Linked List)
3) Fibonacci
4) Climbing Stairs
5) Pow(x, n)

Требования:
- только рекурсия (без for/while/do while)
- для каждой задачи: head recursion и tail recursion
"""


# ---------------------------
# Task 1: Reverse String
# ---------------------------
def reverse_string_head(s: str) -> str:
    """
    Head recursion:
    reverse("tiger") = reverse("iger") + "t"
    """
    if s == "":
        return ""
    return reverse_string_head(s[1:]) + s[0]


def reverse_string_tail(s: str) -> str:
    """
    Tail recursion:
    переносим текущий символ в начало аккумулятора.
    """
    def helper(index: int, acc: str) -> str:
        if index == len(s):
            return acc
        return helper(index + 1, s[index] + acc)

    return helper(0, "")


# ---------------------------
# Task 2: Swap Nodes in Pairs
# ---------------------------
class ListNode:
    def __init__(self, val: int = 0, next_node: "ListNode | None" = None):
        self.val = val
        self.next = next_node


def swap_pairs_head(head: ListNode | None) -> ListNode | None:
    """
    Head recursion:
    переставляем первую пару и рекурсивно обрабатываем остаток списка.
    """
    if head is None or head.next is None:
        return head

    first = head
    second = head.next

    first.next = swap_pairs_head(second.next)
    second.next = first
    return second


def swap_pairs_tail(head: ListNode | None) -> ListNode | None:
    """
    Tail recursion:
    prev_tail — хвост уже собранной части результата.
    new_head — голова финального списка после первой перестановки.
    """
    def helper(
        curr: ListNode | None,
        prev_tail: ListNode | None,
        new_head: ListNode | None
    ) -> ListNode | None:
        if curr is None:
            return new_head

        if curr.next is None:
            if prev_tail is not None:
                prev_tail.next = curr
                return new_head
            return curr

        first = curr
        second = curr.next
        nxt = second.next

        second.next = first
        first.next = None

        if new_head is None:
            new_head = second

        if prev_tail is not None:
            prev_tail.next = second

        return helper(nxt, first, new_head)

    return helper(head, None, None)


def build_list(values: list[int], index: int = 0) -> ListNode | None:
    """
    Рекурсивно строит связанный список из Python-списка.
    """
    if index == len(values):
        return None
    return ListNode(values[index], build_list(values, index + 1))


def list_to_string(node: ListNode | None) -> str:
    """
    Рекурсивно превращает связанный список в строку вида [1,2,3].
    """
    def helper(curr: ListNode | None) -> str:
        if curr is None:
            return ""
        if curr.next is None:
            return str(curr.val)
        return str(curr.val) + "," + helper(curr.next)

    return "[" + helper(node) + "]"


# ---------------------------
# Task 3: Fibonacci
# ---------------------------
def fib_head(n: int) -> int:
    """
    Head recursion (классическая формула):
    F(n) = F(n-1) + F(n-2)
    """
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib_head(n - 1) + fib_head(n - 2)


def fib_tail(n: int) -> int:
    """
    Tail recursion:
    a = F(i), b = F(i+1)
    """
    def helper(i: int, a: int, b: int) -> int:
        if i == n:
            return a
        return helper(i + 1, b, a + b)

    return helper(0, 0, 1)


# ---------------------------
# Task 4: Climbing Stairs
# ---------------------------
def climb_stairs_head(n: int) -> int:
    """
    Head recursion:
    ways(n) = ways(n-1) + ways(n-2)
    """
    if n == 1:
        return 1
    if n == 2:
        return 2
    return climb_stairs_head(n - 1) + climb_stairs_head(n - 2)


def climb_stairs_tail(n: int) -> int:
    """
    Tail recursion:
    a = ways(i), b = ways(i+1)
    """
    def helper(i: int, a: int, b: int) -> int:
        if i == n:
            return a
        return helper(i + 1, b, a + b)

    return helper(1, 1, 2)


# ---------------------------
# Task 5: Pow(x, n)
# ---------------------------
def pow_head(x: float, n: int) -> float:
    """
    Head recursion + fast exponentiation.
    """
    def positive_pow(base: float, exp: int) -> float:
        if exp == 0:
            return 1.0
        half = positive_pow(base, exp // 2)
        if exp % 2 == 0:
            return half * half
        return half * half * base

    if n < 0:
        return 1.0 / positive_pow(x, -n)
    return positive_pow(x, n)


def pow_tail(x: float, n: int) -> float:
    """
    Tail recursion + fast exponentiation.
    """
    def helper(base: float, exp: int, acc: float) -> float:
        if exp == 0:
            return acc
        if exp % 2 == 1:
            return helper(base * base, exp // 2, acc * base)
        return helper(base * base, exp // 2, acc)

    if n < 0:
        return helper(1.0 / x, -n, 1.0)
    return helper(x, n, 1.0)


# ---------------------------
# Рекурсивный вывод демо
# ---------------------------
def print_lines(lines: list[str], idx: int = 0) -> None:
    """
    Печать списка строк без циклов.
    """
    if idx == len(lines):
        return
    print(lines[idx])
    print_lines(lines, idx + 1)


if __name__ == "__main__":
    output_lines = [
        "Task 1: Reverse String",
        f'head("tiger") -> {reverse_string_head("tiger")}',
        f'tail("tiger") -> {reverse_string_tail("tiger")}',
        "",
        "Task 2: Swap Nodes in Pairs",
        f"head([1,2,3,4]) -> {list_to_string(swap_pairs_head(build_list([1, 2, 3, 4])))}",
        f"tail([1,2,3,4]) -> {list_to_string(swap_pairs_tail(build_list([1, 2, 3, 4])))}",
        f"head([]) -> {list_to_string(swap_pairs_head(build_list([])))}",
        f"tail([1]) -> {list_to_string(swap_pairs_tail(build_list([1])))}",
        "",
        "Task 3: Fibonacci",
        f"head(2) -> {fib_head(2)}",
        f"tail(3) -> {fib_tail(3)}",
        f"head(4) -> {fib_head(4)}",
        "",
        "Task 4: Climbing Stairs",
        f"head(2) -> {climb_stairs_head(2)}",
        f"tail(3) -> {climb_stairs_tail(3)}",
        "",
        "Task 5: Pow(x, n)",
        f"head(2, 10) -> {pow_head(2, 10)}",
        f"tail(2.1, 3) -> {pow_tail(2.1, 3)}",
        f"head(2, -2) -> {pow_head(2, -2)}",
    ]

    print_lines(output_lines)
