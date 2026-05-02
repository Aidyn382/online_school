#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Добавление новых полей в таблицу Teacher
"""
from app import app, db
from sqlalchemy import text

def migrate_teacher_fields():
    with app.app_context():
        try:
            # Пытаемся добавить новые колонки
            with db.engine.connect() as conn:
                conn.execute(text('ALTER TABLE teacher ADD COLUMN workplace VARCHAR(255)'))
                conn.commit()
            print("✅ Колонка 'workplace' добавлена")
        except Exception as e:
            if 'duplicate column name' in str(e).lower() or 'already exists' in str(e).lower() or 'duplicate' in str(e).lower():
                print("⚠️ Колонка 'workplace' уже существует")
            else:
                print(f"⚠️ Ошибка при добавлении 'workplace': {e}")
        
        try:
            with db.engine.connect() as conn:
                conn.execute(text('ALTER TABLE teacher ADD COLUMN education TEXT'))
                conn.commit()
            print("✅ Колонка 'education' добавлена")
        except Exception as e:
            if 'duplicate column name' in str(e).lower() or 'already exists' in str(e).lower() or 'duplicate' in str(e).lower():
                print("⚠️ Колонка 'education' уже существует")
            else:
                print(f"⚠️ Ошибка при добавлении 'education': {e}")
        
        try:
            with db.engine.connect() as conn:
                conn.execute(text('ALTER TABLE teacher ADD COLUMN experience VARCHAR(255)'))
                conn.commit()
            print("✅ Колонка 'experience' добавлена")
        except Exception as e:
            if 'duplicate column name' in str(e).lower() or 'already exists' in str(e).lower() or 'duplicate' in str(e).lower():
                print("⚠️ Колонка 'experience' уже существует")
            else:
                print(f"⚠️ Ошибка при добавлении 'experience': {e}")
        
        print("\n✅ Миграция завершена!")

if __name__ == "__main__":
    migrate_teacher_fields()

