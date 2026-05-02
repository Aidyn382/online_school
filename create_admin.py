#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db, User

def create_admin():
    with app.app_context():
        # Проверяем, есть ли уже админ
        admin = User.query.filter_by(email='admin@school.kz').first()
        
        if admin:
            print(f"✅ Админ уже существует!")
            print(f"   Email: {admin.email}")
            print(f"   Пароль: admin123")
            return
        
        # Создаем нового админа
        admin = User()
        admin.email = 'admin@school.kz'
        admin.name = 'Админ'
        admin.role = 'admin'
        admin.set_password('admin123')
        
        db.session.add(admin)
        db.session.commit()
        
        print("✅ Админ создан!")
        print(f"   Email: {admin.email}")
        print(f"   Пароль: admin123")

if __name__ == '__main__':
    create_admin()

