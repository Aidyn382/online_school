#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для добавления кураторов в базу данных
"""
from app import app, db, Curator
from werkzeug.security import generate_password_hash

def add_curators():
    with app.app_context():
        curators_data = [
            {
                "full_name": "Айгүл Нұрланова",
                "email": "aigul.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87001234567",
                "city": "Алматы"
            },
            {
                "full_name": "Ерлан Қасымов",
                "email": "erlan.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87002345678",
                "city": "Астана"
            },
            {
                "full_name": "Алма Нұртазина",
                "email": "alma.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87003456789",
                "city": "Шымкент"
            },
            {
                "full_name": "Дәулет Серікбаев",
                "email": "daulet.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87004567890",
                "city": "Алматы"
            },
            {
                "full_name": "Гүлнұр Ахметова",
                "email": "gulnur.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87005678901",
                "city": "Астана"
            },
            {
                "full_name": "Бауыржан Төлеуов",
                "email": "bauyrzhan.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87006789012",
                "city": "Алматы"
            },
            {
                "full_name": "Жанар Құдайбергенова",
                "email": "zhanar.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87007890123",
                "city": "Ақтау"
            },
            {
                "full_name": "Нұрлан Байжанов",
                "email": "nurlan.curator@onlineschool.kz",
                "password": "curator123",
                "phone": "87008901234",
                "city": "Алматы"
            }
        ]
        
        added_count = 0
        for curator_data in curators_data:
            # Проверяем, существует ли куратор с таким именем
            existing = Curator.query.filter_by(full_name=curator_data["full_name"]).first()
            if existing:
                print(f"⚠️ '{curator_data['full_name']}' қазірдің өзінде бар, өткізіп жіберілді.")
                continue
            
            curator = Curator()
            curator.full_name = curator_data["full_name"]
            curator.email = curator_data["email"]
            curator.phone = curator_data["phone"]
            curator.city = curator_data["city"]
            curator.set_password(curator_data["password"])
            
            db.session.add(curator)
            added_count += 1
            print(f"✅ '{curator_data['full_name']}' - {curator_data['email']}")
        
        if added_count > 0:
            db.session.commit()
            print(f"\n🎉 Барлығы {added_count} куратор қосылды!")
        else:
            print("\n⚠️ Жаңа куратор қосылмады (барлығы қазірдің өзінде бар)")
        
        total = Curator.query.count()
        print(f"📊 Барлығы базада {total} куратор бар")

if __name__ == "__main__":
    add_curators()

