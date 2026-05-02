#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db, User

def reset_admin_password():
    with app.app_context():
        # Находим администратора
        admin = User.query.filter_by(email='admin@school.kz').first()
        
        if not admin:
            # Если админа нет, создаем нового
            admin = User()
            admin.email = 'admin@school.kz'
            admin.name = 'Админ'
            admin.role = 'admin'
            print("✅ Создан новый администратор")
        else:
            print("✅ Найден существующий администратор")
        
        # Устанавливаем пароль заново
        admin.set_password('admin123')
        admin.role = 'admin'  # Убеждаемся, что роль правильная
        
        db.session.add(admin)
        db.session.commit()
        
        print("✅ Пароль администратора сброшен!")
        print(f"   Email: {admin.email}")
        print(f"   Пароль: admin123")
        print(f"   Роль: {admin.role}")

if __name__ == '__main__':
    reset_admin_password()


















