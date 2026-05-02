#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db
from app import Teacher, Course

def update_all_teachers():
    with app.app_context():
        # Получаем всех преподавателей
        teachers = Teacher.query.all()
        courses = Course.query.filter_by(is_deleted=False).all()
        
        if not courses:
            print("Курстар табылмады!")
            return
        
        print(f"Табылған {len(teachers)} оқытушы және {len(courses)} курс")
        
        # Распределяем курсы между преподавателями
        course_index = 0
        
        for teacher in teachers:
            # Исправляем номер телефона (оставляем только цифры, максимум 11)
            if teacher.phone:
                phone_cleaned = ''.join(filter(str.isdigit, teacher.phone))[:11]
                if phone_cleaned != teacher.phone:
                    teacher.phone = phone_cleaned
                    print(f"  {teacher.full_name}: телефон исправлен: {teacher.phone}")
            
            # Добавляем опыт работы, если его нет
            if not teacher.experience or teacher.experience.strip() == '':
                # Генерируем случайный опыт от 2 до 10 лет
                import random
                years = random.randint(2, 10)
                teacher.experience = f"{years} жыл"
                print(f"  {teacher.full_name}: добавлен опыт: {teacher.experience}")
            
            # Добавляем курсы (каждому преподавателю 2-4 курса)
            import random
            num_courses = random.randint(2, min(4, len(courses)))
            selected_courses = random.sample(courses, num_courses)
            
            # Удаляем старые связи
            for course in list(teacher.courses):
                teacher.courses.remove(course)
            
            # Добавляем новые курсы
            for course in selected_courses:
                if course not in teacher.courses:
                    teacher.courses.append(course)
            
            course_titles = [c.title for c in selected_courses]
            print(f"  {teacher.full_name}: добавлены курсы: {', '.join(course_titles)}")
        
        # Сохраняем изменения
        db.session.commit()
        print(f"\n✅ Барлық {len(teachers)} оқытушы жаңартылды!")
        print("   - Телефон нөмірлері түзетілді")
        print("   - Тәжірибесі қосылды")
        print("   - Курстар тағайындалды")

if __name__ == '__main__':
    update_all_teachers()

