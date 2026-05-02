#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db

def recreate_db():
    with app.app_context():
        # Пересоздаем все таблицы с новыми колонками
        db.drop_all()
        db.create_all()
        print("✅ База данных пересоздана с новыми колонками для групп!")
        print("   - lessons_per_week")
        print("   - selected_days")

if __name__ == '__main__':
    recreate_db()

