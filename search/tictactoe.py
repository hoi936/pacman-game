# ===============================
# TreeNode class để biểu diễn cây
# ===============================

class TreeNode:
    def __init__(self, value=None):
        self.value = value     # giá trị của node (nếu là lá thì là điểm số)
        self.children = []     # danh sách node con

    def add_child(self, child):
        self.children.append(child)


# ===============================
# Thuật toán Alpha-Beta Pruning
# ===============================

def MaxValue(node, alpha, beta):
    # Nếu node là lá
    if len(node.children) == 0:
        return node

    node.value = -100000  # giá trị khởi tạo (tương ứng -∞)
    for child in node.children:
        temp = MinValue(child, alpha, beta)
        if temp.value > node.value:
            node.value = temp.value

        # Cắt tỉa
        if node.value >= beta:
            return node
        if node.value > alpha:
            alpha = node.value

    return node


def MinValue(node, alpha, beta):
    # Nếu node là lá
    if len(node.children) == 0:
        return node

    node.value = 100000  # giá trị khởi tạo (tương ứng +∞)
    for child in node.children:
        temp = MaxValue(child, alpha, beta)
        if temp.value < node.value:
            node.value = temp.value

        # Cắt tỉa
        if node.value <= alpha:
            return node
        if node.value < beta:
            beta = node.value

    return node


def Alpha_Beta_Search(state):
    return MaxValue(state, -100000, 100000)


# ===============================
# Ví dụ chạy thử
# ===============================
if __name__ == "__main__":
    # Tạo một cây nhỏ để test
    root = TreeNode()

    # Cấp 1
    a = TreeNode()
    b = TreeNode()
    root.add_child(a)
    root.add_child(b)

    # Cấp 2 - nhánh a
    a1 = TreeNode
    ()
    a2 = TreeNode()
    a.add_child(a1)
    a.add_child(a2)

    # Cấp 2 - nhánh b
    b1 = TreeNode()
    b2 = TreeNode()
    b.add_child(b1)
    b.add_child(b2)

    # Cấp 3 (lá với giá trị)
    a1.add_child(TreeNode(3))
    a1.add_child(TreeNode(5))
    a2.add_child(TreeNode(6))
    a2.add_child(TreeNode(9))

    b1.add_child(TreeNode(1))
    b1.add_child(TreeNode(2))
    b2.add_child(TreeNode(0))
    b2.add_child(TreeNode(-1))

    # Chạy Alpha-Beta
    result = Alpha_Beta_Search(root)
    print("Giá trị tốt nhất tìm được:", result.value)
