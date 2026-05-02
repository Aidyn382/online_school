#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для добавления групп в базу данных
"""
from app import app, db, Course, Teacher, Group
import json
import random

def add_groups():
    with app.app_context():
        courses = Course.query.filter_by(is_deleted=False).all()
        teachers = Teacher.query.all()
        
        if not courses:
            print("❌ Курстар табылмады! Алдымен курстарды қосыңыз.")
            return
        
        if not teachers:
            print("❌ Оқытушылар табылмады! Алдымен оқытушыларды қосыңыз.")
            return
        
        # Дни недели на казахском
        days = {
            'monday': 'Дүйсенбі',
            'tuesday': 'Сейсенбі',
            'wednesday': 'Сәрсенбі',
            'thursday': 'Бейсенбі',
            'friday': 'Жұма',
            'saturday': 'Сенбі',
            'sunday': 'Жексенбі'
        }
        
        # Времена занятий
        times = ['09:00', '10:00', '11:00', '14:00', '15:00', '16:00', '17:00', '18:00', '19:00']
        
        # Названия групп
        group_names = ['A', 'B', 'C', 'D']
        
        added_count = 0
        
        for course in courses:
            # Получаем учителей, связанных с этим курсом
            course_teachers = []
            if course.teachers:
                course_teachers = list(course.teachers.all())
            elif course.teacher_id:
                direct_teacher = Teacher.query.get(course.teacher_id)
                if direct_teacher:
                    course_teachers.append(direct_teacher)
            
            # Если нет связанных учителей, берем случайных
            if not course_teachers:
                course_teachers = random.sample(teachers, min(2, len(teachers)))
            
            # Создаем 2-3 группы для каждого курса
            num_groups = random.randint(2, 3)
            
            for i in range(num_groups):
                group_name = f"{course.title} - {group_names[i % len(group_names)]}"
                
                # Проверяем, существует ли группа с таким названием
                existing = Group.query.filter_by(name=group_name, course_id=course.id).first()
                if existing:
                    print(f"⚠️ '{group_name}' тобы қазірдің өзінде бар, өткізіп жіберілді.")
                    continue
                
                # Выбираем случайного учителя из связанных с курсом
                teacher = random.choice(course_teachers) if course_teachers else None
                
                # Количество занятий в неделю (1-3)
                lessons_per_week = random.randint(1, 3)
                
                # Выбираем дни и время
                available_days = list(days.keys())
                selected_days_data = []
                
                for j in range(lessons_per_week):
                    if not available_days:
                        break
                    day = random.choice(available_days)
                    available_days.remove(day)
                    time = random.choice(times)
                    selected_days_data.append({
                        'day': day,
                        'time': time
                    })
                
                # Создаем группу
                group = Group()
                group.name = group_name
                group.course_id = course.id
                group.teacher_id = teacher.id if teacher else None
                group.max_students = random.choice([10, 12, 15])
                group.current_students = random.randint(0, group.max_students - 2)
                group.lessons_per_week = lessons_per_week
                group.selected_days = json.dumps(selected_days_data) if selected_days_data else None
                
                # Формируем schedule строку для отображения
                schedule_parts = []
                for item in selected_days_data:
                    day_label = days.get(item['day'], item['day'])
                    schedule_parts.append(f"{day_label}, {item['time']}")
                group.schedule = "; ".join(schedule_parts) if schedule_parts else None
                
                db.session.add(group)
                added_count += 1
                
                teacher_name = teacher.full_name if teacher else "Оқытушы тағайындалмаған"
                print(f"✅ '{group_name}' тобы қосылды (Оқытушы: {teacher_name}, Оқушылар: {group.current_students}/{group.max_students})")
        
        if added_count > 0:
            db.session.commit()
            print(f"\n🎉 Барлығы {added_count} топ қосылды!")
        else:
            print("\n⚠️ Жаңа топ қосылмады (барлығы қазірдің өзінде бар)")
        
        total = Group.query.count()
        print(f"📊 Барлығы базада {total} топ бар")

if __name__ == "__main__":
    add_groups()

