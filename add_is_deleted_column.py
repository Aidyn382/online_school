#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Добавление колонки is_deleted в таблицу Course
"""
from app import app, db
from sqlalchemy import text

def add_is_deleted_column():
    with app.app_context():
        try:
            with db.engine.connect() as conn:
                conn.execute(text('ALTER TABLE course ADD COLUMN is_deleted BOOLEAN DEFAULT 0'))
                conn.commit()
            print("✅ Колонка 'is_deleted' добавлена")
        except Exception as e:
            if 'duplicate column name' in str(e).lower() or 'already exists' in str(e).lower() or 'duplicate' in str(e).lower():
                print("⚠️ Колонка 'is_deleted' уже существует")
            else:
                print(f"⚠️ Ошибка при добавлении 'is_deleted': {e}")
        
        print("\n✅ Миграция завершена!")

if __name__ == "__main__":
    add_is_deleted_column()

