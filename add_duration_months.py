#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db
from app import Course
import sqlite3
import os

def add_duration_months_column():
    with app.app_context():
        db_path = 'app.db'
        if not os.path.exists(db_path):
            print("❌ База данных не найдена. Создаю новую...")
            db.create_all()
            print("✅ База данных создана")
            return
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        try:
            # Проверяем, существует ли колонка
            cursor.execute("PRAGMA table_info(course)")
            columns = [column[1] for column in cursor.fetchall()]
            
            if 'duration_months' not in columns:
                # Добавляем колонку
                cursor.execute("ALTER TABLE course ADD COLUMN duration_months INTEGER DEFAULT 1")
                conn.commit()
                print("✅ Колонка duration_months добавлена в таблицу course")
            else:
                print("ℹ️ Колонка duration_months уже существует")
            
            # Обновляем существующие курсы, если у них нет значения
            cursor.execute("UPDATE course SET duration_months = 1 WHERE duration_months IS NULL")
            conn.commit()
            print("✅ Существующие курсы обновлены")
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            import traceback
            traceback.print_exc()
            conn.rollback()
        finally:
            conn.close()

if __name__ == '__main__':
    add_duration_months_column()

