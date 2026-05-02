#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db, Enrollment, Course, Teacher, Group, Student
from datetime import datetime, timedelta
import random

def add_enrollments():
    with app.app_context():
        # Получаем все курсы, учителей и группы
        courses = Course.query.filter_by(is_deleted=False).all()
        teachers = Teacher.query.filter_by(is_deleted=False).all()
        groups = Group.query.filter_by(is_deleted=False).all()
        
        if not courses or not teachers or not groups:
            print("❌ Ошибка: Нужны курсы, учителя и группы для создания запросов")
            return
        
        # Казахские имена и фамилии
        first_names = [
            "Айжан", "Айнур", "Алма", "Аружан", "Асель", "Айгерим", "Айгуль", "Айсулу", 
            "Алтынай", "Амина", "Аружан", "Асель", "Балжан", "Гульнара", "Дана", "Динара",
            "Елена", "Жанар", "Зарина", "Камила", "Лейла", "Мадина", "Назгуль", "Нурия",
            "Рая", "Сабина", "Сауле", "Томирис", "Улбосын", "Эльвира"
        ]
        
        last_names = [
            "Нурланова", "Абдуллаева", "Касымова", "Ибрагимова", "Омарова", "Ахметова",
            "Баймуратова", "Жумабекова", "Калиева", "Мухамедова", "Садыкова", "Темирова",
            "Уалиева", "Хасанова", "Шарипова", "Алиева", "Бекова", "Газизова", "Даулетова",
            "Ермекова", "Жаныбекова", "Караева", "Муканова", "Нургалиева", "Оспанова"
        ]
        
        # Email домены
        email_domains = ["gmail.com", "mail.ru", "yandex.kz", "mail.kz", "outlook.com"]
        
        # Номера телефонов (начинаются с 8)
        phone_prefixes = ["8700", "8701", "8702", "8705", "8707", "8708", "8775", "8777", "8778"]
        
        # Карты (16 цифр)
        card_numbers = [
            "1234567890123456", "2345678901234567", "3456789012345678", "4567890123456789",
            "5678901234567890", "6789012345678901", "7890123456789012", "8901234567890123",
            "9012345678901234", "0123456789012345", "1111222233334444", "2222333344445555",
            "3333444455556666", "4444555566667777", "5555666677778888", "6666777788889999",
            "7777888899990000", "8888999900001111", "9999000011112222", "0000111122223333"
        ]
        
        # Имена для карт
        card_holders = [
            "NURBOLAT NURZHANOV", "AIDAR KASYMOV", "ALIBEK IBRAHIMOV", "ASLAN OMAROV",
            "BAURZHAN AKHMETOV", "DANIYAR BAYMURATOV", "ERLAN ZHUMABEKOV", "FARID KALIEV",
            "GALYM MUKHAMEDOV", "ZHASULAN SADYKOV", "KALYBEK TEMIROV", "MADIN UALIEV",
            "NURSULTAN KHASANOV", "OLZHAS SHARIPOV", "RUSTEM ALIEV", "SANZHAR BEKOV",
            "TALGAT GAZIZOV", "ULAN DAULETOV", "YERBOLAT ERMEKOV", "ZHANIBEK ZHANYBEKOV"
        ]
        
        enrollments_created = 0
        skipped = 0
        
        # Создаем 50 запросов со статусом "в ожидании"
        attempts = 0
        max_attempts = 200  # Максимум попыток найти подходящую группу
        
        while enrollments_created < 50 and attempts < max_attempts:
            attempts += 1
            
            # Выбираем случайный курс
            course = random.choice(courses)
            
            # Выбираем учителя, который преподает этот курс
            course_teachers = [t for t in teachers if course in t.courses]
            if not course_teachers:
                # Если нет учителей для курса, выбираем любого
                teacher = random.choice(teachers)
            else:
                teacher = random.choice(course_teachers)
            
            # Сначала ищем группу этого учителя для этого курса
            teacher_groups = [g for g in groups if g.teacher_id == teacher.id and g.course_id == course.id and g.current_students < g.max_students]
            if not teacher_groups:
                # Если нет подходящих групп у этого учителя, ищем группы других учителей для этого курса
                course_groups = [g for g in groups if g.course_id == course.id and g.current_students < g.max_students]
                if not course_groups:
                    # Если вообще нет свободных групп для курса, пропускаем
                    skipped += 1
                    continue
                group = random.choice(course_groups)
                teacher = group.teacher if group.teacher else teacher
            else:
                group = random.choice(teacher_groups)
            
            # Генерируем данные студента
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            full_name = f"{first_name} {last_name}"
            email = f"{first_name.lower()}.{last_name.lower()}{enrollments_created}@{random.choice(email_domains)}"
            phone = f"{random.choice(phone_prefixes)}{random.randint(1000000, 9999999)}"
            
            # Создаем запрос
            enrollment = Enrollment()
            enrollment.student_name = full_name
            enrollment.student_email = email
            enrollment.student_phone = phone
            enrollment.course_id = course.id
            enrollment.teacher_id = teacher.id
            enrollment.group_id = group.id
            enrollment.payment_amount = course.price if course.price else random.randint(50000, 200000)
            enrollment.card_number = card_numbers[enrollments_created % len(card_numbers)][-4:]  # Последние 4 цифры
            enrollment.card_holder = card_holders[enrollments_created % len(card_holders)]
            
            # Все запросы со статусом "в ожидании"
            enrollment.status = "pending"
            enrollment.created_at = datetime.utcnow() - timedelta(days=random.randint(1, 7))
            
            # При создании запроса место резервируется автоматически через статус 'pending'
            # current_students не меняется, так как это только резерв, а не реальный ученик
            # Проверяем доступность места
            if group:
                real_students = Enrollment.query.filter_by(group_id=group.id, status='approved', is_deleted=False).count()
                reserved_places = Enrollment.query.filter_by(group_id=group.id, status='pending', is_deleted=False).count()
                if real_students + reserved_places >= group.max_students:
                    # Если группа полная, пропускаем этот запрос
                    continue
            
            db.session.add(enrollment)
            enrollments_created += 1
        
        db.session.commit()
        
        print(f"\n✅ Создано {enrollments_created} запросов:")
        print(f"   - Все запросы со статусом 'В ожидании' (pending)")
        print(f"   - После одобрения запросы автоматически появятся в панели 'Оқушылар'")

if __name__ == "__main__":
    add_enrollments()

