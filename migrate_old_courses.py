#!/usr/bin/env python3
"""
Скрипт для миграции старых курсов: автоматически связывает курсы с преподавателями
через поле teacher_id в связь many-to-many
"""

from app import app, db
from app import Course, Teacher

with app.app_context():
    # Находим все курсы, у которых есть teacher_id, но нет связи через many-to-many
    courses = Course.query.filter(Course.teacher_id.isnot(None)).all()
    
    updated_count = 0
    for course in courses:
        if course.teacher_id:
            teacher = Teacher.query.get(course.teacher_id)
            if teacher:
                # Проверяем, нет ли уже такой связи
                if course not in teacher.courses:
                    teacher.courses.append(course)
                    updated_count += 1
                    print(f"✓ Связан курс '{course.title}' с преподавателем '{teacher.full_name}'")
                else:
                    print(f"  Курс '{course.title}' уже связан с '{teacher.full_name}'")
    
    if updated_count > 0:
        db.session.commit()
        print(f"\n✅ Успешно обновлено {updated_count} курсов")
    else:
        print("\n✅ Все курсы уже связаны с преподавателями")

