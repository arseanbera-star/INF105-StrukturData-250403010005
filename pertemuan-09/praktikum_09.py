from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # --- TUGAS 1: METODE ANALISIS PROPERTI STRUKTURAL ---
    def get_height(self, node):
        """
        Menghitung tinggi pohon berdasarkan jumlah edge (garis) terpanjang.
        Catatan: Pohon kosong memiliki tinggi -1; pohon hanya root memiliki tinggi 0.
        """
        if node is None:
            return -1
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        """Menghitung jumlah total simpul (node) dalam pohon."""
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        """Menghitung jumlah simpul daun (leaf node tanpa anak)."""
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    # --- TUGAS 2: METODE TRAVERSAL DFS ---
    def preorder_traversal(self, node, result=None):
        """Penelusuran NLR (Node -> Left -> Right)."""
        if result is None:
            result = []
        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)
        return result

    def inorder_traversal(self, node, result=None):
        """Penelusuran LNR (Left -> Node -> Right)."""
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)
        return result

    def postorder_traversal(self, node, result=None):
        """Penelusuran LRN (Left -> Right -> Node)."""
        if result is None:
            result = []
        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)
        return result

    # --- TUGAS 3: METODE TRAVERSAL BFS ---
    def level_order_traversal(self):
        """Penelusuran BFS (Level demi Level) menggunakan LinkedQueue kustom."""
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)
            if current.right is not None:
                queue.enqueue(current.right)

        return result


# --- TUGAS 2 (STUDI KASUS): KALKULASI UKURAN DIREKTORI (POST-ORDER) ---
def calculate_total_size(node):
    """Menghitung total ukuran direktori menggunakan pola Post-Order Traversal."""
    if node is None:
        return 0
    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)
    # node.data menyimpan tuple (nama_item, ukuran_kb) atau nilai ukuran dalam KB
    current_size = node.data[1] if isinstance(node.data, tuple) else node.data
    return left_size + right_size + current_size


# --- TUGAS 3: REKONSTRUKSI POHON DARI PRE-ORDER & IN-ORDER ---
def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari urutan Pre-Order dan In-Order."""
    if not preorder_list or not inorder_list:
        return None

    # Elemen pertama Pre-Order selalu merupakan Root
    root_val = preorder_list[0]
    root = TreeNode(root_val)

    # Temukan indeks Root pada In-Order untuk membagi Subtree Kiri & Kanan
    mid_idx = inorder_list.index(root_val)

    # Rekursi untuk membangun Subtree Kiri dan Subtree Kanan
    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )
    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root


if __name__ == "__main__":
    # 1. Uji Tugas 1: Konstruksi Binary Tree & Properti Struktural
    tree = BinaryTree('A')
    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')
    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')
    tree.root.right.right = TreeNode('F')

    print("=== TUGAS 1: PROPERTI STRUKTURAL ===")
    print("Tinggi Pohon (Height):", tree.get_height(tree.root))
    print("Jumlah Simpul (Nodes):", tree.count_nodes(tree.root))
    print("Jumlah Daun (Leaves) :", tree.count_leaves(tree.root))

    # 2. Uji Tugas 2: Traversal DFS & Studi Kasus Ukuran Direktori
    print("\n=== TUGAS 2: TRAVERSAL DFS & UKURAN DIREKTORI ===")
    print("Pre-Order :", tree.preorder_traversal(tree.root))
    print("In-Order  :", tree.inorder_traversal(tree.root))
    print("Post-Order:", tree.postorder_traversal(tree.root))

    dir_tree = BinaryTree(("Root", 0))
    dir_tree.root.left = TreeNode(("Dokumen", 0))
    dir_tree.root.right = TreeNode(("Media", 0))
    dir_tree.root.left.left = TreeNode(("Skripsi.pdf", 2400))
    dir_tree.root.left.right = TreeNode(("Laporan.docx", 600))
    dir_tree.root.right.right = TreeNode(("Video_Demo.mp4", 15000))
    print("Total Ukuran Direktori Root:", calculate_total_size(dir_tree.root), "KB")

    # 3. Uji Tugas 3: Traversal BFS & Rekonstruksi Pohon
    print("\n=== TUGAS 3: TRAVERSAL BFS & REKONSTRUKSI POHON ===")
    print("Level-Order (BFS):", tree.level_order_traversal())

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']
    reconstructed_tree = BinaryTree()
    reconstructed_tree.root = build_tree_from_traversal(pre_seq, in_seq)
    print(
        "Post-Order Hasil Rekonstruksi:",
        reconstructed_tree.postorder_traversal(reconstructed_tree.root)
    )