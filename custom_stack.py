def is_valid_parentheses(s: str) -> bool:
    """
    Return True if the string contains valid, balanced parentheses.
    Only (), {}, and [] are considered valid.
    """
    stack = []
    parentheses_list = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in parentheses_list.values():  # If it's an opening bracket
            stack.append(char)
        elif char in parentheses_list.keys():  # If it's a closing bracket
            if not stack or stack[-1] != parentheses_list[char]:
                return False
            stack.pop()

    return len(stack) == 0
