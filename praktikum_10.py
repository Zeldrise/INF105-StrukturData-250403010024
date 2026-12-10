
class BSTNode:
    """Representasi satu simpul pada Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) dari nol."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    def search(self, key):
        """Mencari kunci dan mengembalikan True atau False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    
    def find_min_node(self, node):
        """Mencari simpul dengan nilai terkecil."""
        current = node

        while current is not None and current.left is not None:
            current = current.left

        return current

    def delete(self, key):
        """Menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # Mencari posisi simpul
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:
            # Kasus 1 dan 2: Tidak memiliki anak kiri
            if node.left is None:
                return node.right

            # Kasus 2: Tidak memiliki anak kanan
            elif node.right is None:
                return node.left

            # Kasus 3: Memiliki dua anak
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node

    
    def get_height(self, node):
        """Menghitung tinggi pohon. Pohon kosong = -1."""
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def get_balance_factor(self, node):
        """Menghitung Balance Factor."""
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )

def right_rotate(z):
    """Single Right Rotation untuk kasus Left-Left."""
    y = z.left
    t3 = y.right

    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    """Single Left Rotation untuk kasus Right-Right."""
    y = z.right
    t2 = y.left

    y.left = z
    z.right = t2

    return y


if __name__ == "__main__":
    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for value in data:
        bst.insert(value)

    print("Inorder Traversal:", bst.inorder_traversal())

    print("Search 40:", bst.search(40))
    print("Search 99:", bst.search(99))


    print("\n--- Pengujian Delete ---")

    bst.delete(20)
    print("Setelah menghapus 20:", bst.inorder_traversal())

    bst.delete(30)
    print("Setelah menghapus 30:", bst.inorder_traversal())

    bst.delete(50)
    print("Setelah menghapus 50:", bst.inorder_traversal())

    print("Root baru:", bst.root.key)


    print("\n--- Eksperimen Balanced vs Skewed BST ---")

    # Balanced BST
    bst_balanced = BinarySearchTree()

    for value in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(value)

    print("\nBalanced BST:")
    print("Height:", bst_balanced.get_height(bst_balanced.root))
    print("Balance Factor:", bst_balanced.get_balance_factor(bst_balanced.root))

    # Skewed BST
    bst_skewed = BinarySearchTree()

    for value in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(value)

    print("\nSkewed BST:")
    print("Height:", bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor:", bst_skewed.get_balance_factor(bst_skewed.root))

    # Simulasi rotasi kiri berulang
    bst_skewed.root = left_rotate(bst_skewed.root)
    bst_skewed.root = left_rotate(bst_skewed.root)
    bst_skewed.root = left_rotate(bst_skewed.root)

    print("\nSetelah Simulasi Left Rotation:")
    print("Root:", bst_skewed.root.key)
    print("Height:", bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor:", bst_skewed.get_balance_factor(bst_skewed.root))
