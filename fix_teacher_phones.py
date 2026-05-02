#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для исправления номеров телефонов педагогов (замена 7 на 8 в начале)
"""
from app import app, db, Teacher

def fix_teacher_phones():
    with app.app_context():
        teachers = Teacher.query.all()
        updated_count = 0
        
        for teacher in teachers:
            if teacher.phone and teacher.phone.startswith('7'):
                # Заменяем первую 7 на 8
                old_phone = teacher.phone
                teacher.phone = '8' + teacher.phone[1:]
                updated_count += 1
                print(f"✅ {teacher.full_name}: {old_phone} → {teacher.phone}")
        
        if updated_count > 0:
            db.session.commit()
            print(f"\n🎉 Барлығы {updated_count} оқытушының телефон нөмірі жаңартылды!")
        else:
            print("\n⚠️ Ешқандай өзгеріс жоқ")
        
        total = Teacher.query.count()
        print(f"📊 Барлығы базада {total} оқытушы бар")

if __name__ == "__main__":
    fix_teacher_phones()

