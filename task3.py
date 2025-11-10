from collections import deque
from student import Student


class BSTNode:
    def __init__(self, student: Student):
        self.student = student
        self.left = None
        self.right = None


class SplayTree:
    def __init__(self):
        self.root = None

    def rotate_right(self, y: BSTNode) -> BSTNode:
        x = y.left
        if x is None:
            return y
        y.left = x.right
        x.right = y
        return x

    def rotate_left(self, x: BSTNode) -> BSTNode:
        y = x.right
        if y is None:
            return x
        x.right = y.left
        y.left = x
        return y

    def splay(self, key: int):
        self.root = self._splay(self.root, key)

    def _splay(self, node: BSTNode | None, key: int) -> BSTNode:
        if node is None or node.student.missed_hours == key:
            return node
        
        node_key = node.student.missed_hours
        
        if key < node_key:
            if node.left is None:
                return node
            
            left_key = node.left.student.missed_hours
            
            if key < left_key:
                node.left.left = self._splay(node.left.left, key)
                node = self.rotate_right(node)
            elif key > left_key:
                node.left.right = self._splay(node.left.right, key)
                if node.left.right:
                    node.left = self.rotate_left(node.left)
            
            if node.left:
                return self.rotate_right(node)
            else:
                return node
        
        else:
            if node.right is None:
                return node
            
            right_key = node.right.student.missed_hours
            
            if key > right_key:
                node.right.right = self._splay(node.right.right, key)
                node = self.rotate_left(node)
            elif key < right_key:
                node.right.left = self._splay(node.right.left, key)
                if node.right.left:
                    node.right = self.rotate_right(node.right)
            
            if node.right:
                return self.rotate_left(node)
            else:
                return node

    def insert(self, student: Student):
        if self.root is None:
            self.root = BSTNode(student)
            return
        
        self._insert_bst(self.root, student)
        self.splay(student.missed_hours)

    def _insert_bst(self, node: BSTNode, student: Student):
        key = student.missed_hours
        node_key = node.student.missed_hours
        
        if key < node_key:
            if node.left is None:
                node.left = BSTNode(student)
            else:
                self._insert_bst(node.left, student)
        elif key > node_key:
            if node.right is None:
                node.right = BSTNode(student)
            else:
                self._insert_bst(node.right, student)

    def search(self, key: int) -> Student | None:
        if self.root is None:
            return None
        
        self.root = self._splay(self.root, key)
        
        if self.root and self.root.student.missed_hours == key:
            return self.root.student
        return None

    def display_bfs(self):
        if self.root is None:
            print("Дерево порожнє")
            return
        
        queue = deque([self.root])
        level = []
        current_level_size = 1
        
        print("Обхід у ширину (BFT):")
        while queue:
            node = queue.popleft()
            level.append(node.student.missed_hours)
            current_level_size -= 1
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            
            if current_level_size == 0:
                print(level)
                level = []
                current_level_size = len(queue)


def task3_main():
    print("\n" + "=" * 60)
    print("ЗАВДАННЯ 3: Збалансоване дерево (Splay Tree)")
    print("=" * 60)
    
    splay_tree = SplayTree()
    
    keys_to_insert = [3, 5, 8, 10, 12, 18]
    
    for key in keys_to_insert:
        student = Student(f"Студент{key}", 1, "КНІТ", key)
        splay_tree.insert(student)
        print(f"\n--- Завдання 3: Splay - Вставлено {key} ---")
        splay_tree.display_bfs()
    
    key_to_find = 8
    print(f"\n--- Пошук ключа {key_to_find} ---")
    result = splay_tree.search(key_to_find)
    
    print("--- Дерево ПІСЛЯ Splay-пошуку (BFT) ---")
    splay_tree.display_bfs()
    
    if result:
        print(f"\nЗнайдено: {result}")
    else:
        print(f"\nКлюч {key_to_find} не знайдено")


if __name__ == "__main__":
    task3_main()


