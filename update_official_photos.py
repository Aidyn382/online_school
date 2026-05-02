#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Обновление на официальные профессиональные фотографии
"""
from app import app, db, Teacher

def update_official_photos():
    with app.app_context():
        # Официальные профессиональные портреты
        teacher_photos = {
            "Айгүл Нұрланқызы": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=500&h=600&fit=crop&auto=format&q=80",
            "Ерлан Қасымов": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&h=600&fit=crop&auto=format&q=80",
            "Алма Нұртазина": "https://images.unsplash.com/photo-1580489944761-15a19d654956?w=500&h=600&fit=crop&auto=format&q=80",
            "Дәулет Серікбаев": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500&h=600&fit=crop&auto=format&q=80",
            "Гүлнұр Ахметова": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=500&h=600&fit=crop&auto=format&q=80",
            "Бауыржан Төлеуов": "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=500&h=600&fit=crop&auto=format&q=80",
            "Жанар Құдайбергенова": "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=500&h=600&fit=crop&auto=format&q=80",
            "Нұрлан Байжанов": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=500&h=600&fit=crop&auto=format&q=80",
            "Айжан Сағынтаева": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=500&h=600&fit=crop&auto=format&q=80",
            "Марат Жұмабеков": "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=500&h=600&fit=crop&auto=format&q=80",
            "Сауле Әбілқасымова": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=500&h=600&fit=crop&auto=format&q=80",
            "Ерболат Нұрғалиев": "https://images.unsplash.com/photo-1508341591423-4347099e1f19?w=500&h=600&fit=crop&auto=format&q=80",
            "Айнур Тасболатова": "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?w=500&h=600&fit=crop&auto=format&q=80",
            "Данияр Құдайбергенов": "https://images.unsplash.com/photo-1519345182560-3f2917c472ef?w=500&h=600&fit=crop&auto=format&q=80",
            "Алтынай Жұмабекова": "https://images.unsplash.com/photo-1487412720507-e7ab37603c6f?w=500&h=600&fit=crop&auto=format&q=80",
            "Талғат Сейтқазиев": "https://images.unsplash.com/photo-1507591064344-4c6ce005b128?w=500&h=600&fit=crop&auto=format&q=80",
            "Жұлдыз Нұрғалиева": "https://images.unsplash.com/photo-1488426862026-3ee34a7d66df?w=500&h=600&fit=crop&auto=format&q=80",
            "Асылбек Мұхамеджанов": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500&h=600&fit=crop&auto=format&q=80",
            "Айжан Нұртазина": "https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?w=500&h=600&fit=crop&auto=format&q=80",
            "Нұрбек Төлеуов": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&h=600&fit=crop&auto=format&q=80"
        }
        
        updated_count = 0
        for name, photo_url in teacher_photos.items():
            teacher = Teacher.query.filter_by(full_name=name).first()
            if teacher:
                teacher.photo_url = photo_url
                updated_count += 1
                print(f"✅ '{name}' - ресми сурет қойылды")
        
        if updated_count > 0:
            db.session.commit()
            print(f"\n🎉 {updated_count} оқытушыға ресми суреттер қойылды!")
        
        # Проверяем все фотографии
        all_teachers = Teacher.query.all()
        print(f"\n📊 Барлығы {len(all_teachers)} оқытушы, олардың {sum(1 for t in all_teachers if t.photo_url)}-сында сурет бар")

if __name__ == "__main__":
    update_official_photos()

