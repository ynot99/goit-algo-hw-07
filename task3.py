from test_tree import Node, root


def sum_tree_values(root: Node | None) -> int:
    """Finds the sum of all values in a binary tree."""
    if root is None:
        return 0

    # Recursively traverse the left and right subtrees and sum their values with the root's value
    return root.val + sum_tree_values(root.left) + sum_tree_values(root.right)


if __name__ == "__main__":
    # Знаходимо суму всіх значень
    total_sum = sum_tree_values(root)
    print(f"Сума всіх значень в дереві: {total_sum}")
