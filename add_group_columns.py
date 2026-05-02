#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db
import sqlite3

def add_group_columns():
    with app.app_context():
        # Подключаемся к базе данных напрямую
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        
        try:
            # Получаем список всех таблиц
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [row[0] for row in cursor.fetchall()]
            print(f"Найденные таблицы: {tables}")
            
            # Ищем таблицу группы (может быть group, groups, или другое имя)
            group_table = None
            for table in tables:
                if 'group' in table.lower():
                    group_table = table
                    break
            
            if not group_table:
                print("❌ Таблица группы не найдена!")
                return
            
            print(f"Используем таблицу: {group_table}")
            
            # Проверяем, существуют ли колонки
            cursor.execute(f'PRAGMA table_info("{group_table}")')
            columns = [row[1] for row in cursor.fetchall()]
            print(f"Существующие колонки: {columns}")
            
            # Добавляем lessons_per_week, если его нет
            if 'lessons_per_week' not in columns:
                cursor.execute(f'ALTER TABLE "{group_table}" ADD COLUMN lessons_per_week INTEGER DEFAULT 1')
                print("✅ Колонка lessons_per_week добавлена")
            else:
                print("ℹ️ Колонка lessons_per_week уже существует")
            
            # Добавляем selected_days, если его нет
            if 'selected_days' not in columns:
                cursor.execute(f'ALTER TABLE "{group_table}" ADD COLUMN selected_days VARCHAR(200)')
                print("✅ Колонка selected_days добавлена")
            else:
                print("ℹ️ Колонка selected_days уже существует")
            
            conn.commit()
            print("\n✅ База данных успешно обновлена!")
            
        except Exception as e:
            conn.rollback()
            print(f"❌ Ошибка: {e}")
        finally:
            conn.close()

if __name__ == '__main__':
    add_group_columns()

