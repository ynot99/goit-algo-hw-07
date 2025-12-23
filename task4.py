class Comment:
    def __init__(self, text: str, author: str) -> None:
        self.text: str = text
        self.author: str = author
        self.replies: list[Comment] = []
        # Instead of removing a comment, we mark it as deleted
        self.is_deleted: bool = False

    def add_reply(self, reply_comment: "Comment") -> None:
        self.replies.append(reply_comment)

    def remove_reply(self) -> None:
        self.is_deleted = True

    def display(self, level=0) -> None:
        # Make indentation based on the level of the comment
        indent = "    " * level

        # Display the comment text or a placeholder if marked as deleted
        if self.is_deleted:
            print(f"{indent}[Цей коментар було видалено]")
        else:
            print(f"{indent}{self.author}: {self.text}")

        # Recursively display all replies
        for reply in self.replies:
            reply.display(level + 1)


root_comment = Comment("Яка чудова книга!", "Бодя")
reply1 = Comment("Книга повне розчарування :(", "Андрій")
reply2 = Comment("Що в ній чудового?", "Марина")

root_comment.add_reply(reply1)
root_comment.add_reply(reply2)

reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
reply1.add_reply(reply1_1)

reply1.remove_reply()

root_comment.display()
