#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Найти и удалить преподавателей с определенными фотографиями
"""
from app import app, db, Teacher

def find_and_remove_teachers():
    with app.app_context():
        # Проверяем всех преподавателей
        all_teachers = Teacher.query.all()
        print("📋 Барлық оқытушылар:\n")
        for teacher in all_teachers:
            print(f"ID: {teacher.id}, Аты: {teacher.full_name}, Фото: {teacher.photo_url}")
        
        # Удаляем преподавателей с проблемными фотографиями
        # Из описаний изображений видно, что это могут быть:
        # - Айнур Тасболатова (рыжевато-коричневые волосы)
        # - Другие с похожими фото
        
        # Проверяем конкретных преподавателей
        teachers_to_remove = [
            "Айнур Тасболатова",  # Рыжевато-коричневые волосы, голубые глаза
        ]
        
        removed_count = 0
        for name in teachers_to_remove:
            teacher = Teacher.query.filter_by(full_name=name).first()
            if teacher:
                print(f"\n🗑️ '{name}' оқытушысы жойылуда...")
                db.session.delete(teacher)
                removed_count += 1
            else:
                print(f"\n⚠️ '{name}' оқытушы табылмады")
        
        if removed_count > 0:
            db.session.commit()
            print(f"\n✅ {removed_count} оқытушы жойылды!")
        else:
            print("\n⚠️ Ешқандай оқытушы жойылмады")
        
        # Показываем оставшихся
        remaining = Teacher.query.all()
        print(f"\n📊 Қалған оқытушылар саны: {len(remaining)}")

if __name__ == "__main__":
    find_and_remove_teachers()

