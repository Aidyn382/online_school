#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Устанавливает пароль teacher123 для всех преподавателей без пароля
"""
from app import app, db, Teacher

def set_passwords():
    with app.app_context():
        teachers = Teacher.query.filter_by(is_deleted=False).all()
        count = 0
        for t in teachers:
            if not t.password_hash:
                t.set_password('teacher123')
                count += 1
                print(f"✅ {t.full_name} — пароль установлен")
        if count > 0:
            db.session.commit()
            print(f"\n🎉 Пароль teacher123 установлен для {count} оқытушы")
        else:
            print("⚠️ Все оқытушы уже имеют пароль")
        print("\nПример входа оқытушы: aigul@onlineschool.kz / teacher123")

if __name__ == "__main__":
    set_passwords()
