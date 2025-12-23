from test_tree import Node, root


def find_max_value(root: Node) -> int:
    """Finds the maximum value in a binary tree."""
    current = root
    # Just go to the rightmost node, because in a BST the largest value is there
    while current.right is not None:
        current = current.right

    return current.val


if __name__ == "__main__":
    max_value = find_max_value(root)
    print(f"Найбільше значення в дереві: {max_value}")
