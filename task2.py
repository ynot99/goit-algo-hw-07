from test_tree import Node, root


def find_min_value(root: Node) -> int:
    """Finds the minimum value in a binary tree."""
    current = root
    # Just go to the leftmost node, because in a BST the smallest value is there
    while current.left is not None:
        current = current.left

    return current.val


if __name__ == "__main__":
    min_value = find_min_value(root)
    print(f"Найменше значення в дереві: {min_value}")
