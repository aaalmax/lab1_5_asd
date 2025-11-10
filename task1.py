import random
from student import Student


def generate_unique_students(n: int) -> list[Student]:
    faculties = ["КНІТ", "ФІОТ", "ФПМ", "ФЕЛ", "ФММ"]
    last_names = ["Іванов", "Петренко", "Сидоренко", "Коваленко", "Шевченко", 
                  "Мельник", "Бондаренко", "Ткаченко", "Морозенко", "Кравченко",
                  "Олійник", "Шевчук", "Бондар", "Кравчук", "Ткачук",
                  "Марченко", "Романенко", "Савченко", "Петренко", "Лисенко"]
    
    possible_hours = [h for h in range(0, 200) if h != 100]
    unique_hours = random.sample(possible_hours, n - 1)
    unique_hours.append(100)
    
    students = []
    for i in range(n):
        missed_hours = unique_hours[i]
        
        if missed_hours == 100:
            students.append(Student("Петренко", 2, "КНІТ", 100))
        else:
            last_name = last_names[i % len(last_names)] + str(i)
            course = random.randint(1, 4)
            faculty = random.choice(faculties)
            students.append(Student(last_name, course, faculty, missed_hours))
    
    random.shuffle(students)
    return students


def sort_students(students_list: list[Student]) -> list[Student]:
    sorted_list = students_list.copy()
    sorted_list.sort(key=lambda s: s.missed_hours)
    return sorted_list


def binary_search_students(sorted_list: list[Student], target_hours: int) -> Student | None:
    left = 0
    right = len(sorted_list) - 1
    
    while left <= right:
        mid = (left + right) // 2
        mid_hours = sorted_list[mid].missed_hours
        
        if mid_hours == target_hours:
            return sorted_list[mid]
        elif mid_hours < target_hours:
            left = mid + 1
        else:
            right = mid - 1
    
    return None


def task1_main():
    print("=" * 60)
    print("ЗАВДАННЯ 1: Бінарний пошук у масиві")
    print("=" * 60)
    
    students = generate_unique_students(20)
    
    print("\n--- Завдання 1: Початковий невпорядкований масив ---")
    for student in students:
        print(student)
    
    sorted_students = sort_students(students)
    
    print("\n--- Масив після сортування (для бінарного пошуку) ---")
    for student in sorted_students:
        print(student)
    
    target = 100
    result = binary_search_students(sorted_students, target)
    
    print(f"\n--- Результат пошуку для {target} годин ---")
    if result:
        print(f"Завдання: Студент, що пропустив {target} год: Факультет - {result.faculty}, Курс - {result.course}")
    else:
        print(f"Студент, що пропустив {target} год, не знайдений.")


if __name__ == "__main__":
    task1_main()

