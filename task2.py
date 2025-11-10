from collections import deque
from student import Student


class BSTNode:
    def __init__(self, student: Student):
        self.student = student
        self.left = None
        self.right = None


class RootInsertionBST:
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

    def insert(self, student: Student):
        self.root = self._insert_at_root(self.root, student)

    def _insert_at_root(self, node: BSTNode | None, student: Student) -> BSTNode:
        if node is None:
            return BSTNode(student)
        
        key = student.missed_hours
        node_key = node.student.missed_hours
        
        if key < node_key:
            node.left = self._insert_at_root(node.left, student)
            return self.rotate_right(node)
        elif key > node_key:
            node.right = self._insert_at_root(node.right, student)
            return self.rotate_left(node)
        else:
            return node

    def search(self, key: int) -> Student | None:
        return self._search(self.root, key)

    def _search(self, node: BSTNode | None, key: int) -> Student | None:
        if node is None:
            return None
        
        node_key = node.student.missed_hours
        if key == node_key:
            return node.student
        elif key < node_key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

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


def task2_main():
    print("\n" + "=" * 60)
    print("ЗАВДАННЯ 2: BST з вставкою в корінь (Root Insertion)")
    print("=" * 60)
    
    bst_root_insert = RootInsertionBST()
    
    students_to_insert = [
        Student("Студент1", 1, "КНІТ", 50),
        Student("Студент2", 2, "ФІОТ", 30),
        Student("Студент3", 3, "ФПМ", 70),
        Student("Студент4", 1, "ФЕЛ", 20)
    ]
    
    for student in students_to_insert:
        bst_root_insert.insert(student)
        print(f"\n--- Завдання 2: Вставлено {student.missed_hours} (тепер це корінь) ---")
        bst_root_insert.display_bfs()
    
    key_to_find = 70
    print(f"\n--- Пошук ключа {key_to_find} ---")
    result = bst_root_insert.search(key_to_find)
    
    if result:
        print(f"Знайдено: {result}")
    else:
        print(f"Ключ {key_to_find} не знайдено")


if __name__ == "__main__":
    task2_main()


