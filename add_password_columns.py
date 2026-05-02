#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для добавления колонок password_hash и email в таблицы teacher и curator
"""
from app import app, db
import sqlite3

def add_password_columns():
    with app.app_context():
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        
        try:
            # Получаем имена таблиц из моделей
            from app import Teacher, Curator
            teacher_table = Teacher.__table__.name
            curator_table = Curator.__table__.name
            
            # Проверяем и добавляем колонки для Teacher
            try:
                cursor.execute(f"ALTER TABLE {teacher_table} ADD COLUMN password_hash VARCHAR(255)")
                print(f"✅ Колонка password_hash добавлена в таблицу {teacher_table}")
            except sqlite3.OperationalError as e:
                if "duplicate column" in str(e).lower() or "already exists" in str(e).lower():
                    print(f"⚠️ Колонка password_hash уже существует в таблице {teacher_table}")
                else:
                    print(f"⚠️ Ошибка при добавлении password_hash в {teacher_table}: {e}")
            
            # Проверяем и добавляем колонки для Curator
            try:
                cursor.execute(f"ALTER TABLE {curator_table} ADD COLUMN email VARCHAR(120)")
                print(f"✅ Колонка email добавлена в таблицу {curator_table}")
            except sqlite3.OperationalError as e:
                if "duplicate column" in str(e).lower() or "already exists" in str(e).lower():
                    print(f"⚠️ Колонка email уже существует в таблице {curator_table}")
                else:
                    print(f"⚠️ Ошибка при добавлении email в {curator_table}: {e}")
            
            try:
                cursor.execute(f"ALTER TABLE {curator_table} ADD COLUMN password_hash VARCHAR(255)")
                print(f"✅ Колонка password_hash добавлена в таблицу {curator_table}")
            except sqlite3.OperationalError as e:
                if "duplicate column" in str(e).lower() or "already exists" in str(e).lower():
                    print(f"⚠️ Колонка password_hash уже существует в таблице {curator_table}")
                else:
                    print(f"⚠️ Ошибка при добавлении password_hash в {curator_table}: {e}")
            
            conn.commit()
            print("\n🎉 Все колонки успешно добавлены!")
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            conn.rollback()
        finally:
            conn.close()

if __name__ == "__main__":
    add_password_columns()

