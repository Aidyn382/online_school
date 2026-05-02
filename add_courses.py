#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для добавления курсов в базу данных
"""
from app import app, db, Course

def add_courses():
    with app.app_context():
        # Проверяем, есть ли уже курсы
        existing = Course.query.count()
        if existing > 0:
            print(f"Базада {existing} курс бар. Жаңа курс қосылады...")
        
        courses_data = [
            {
                "title": "Python",
                "description": "Python бағдарламалау тілін нөлден үйреніңіз. Алгоритмдер, деректер құрылымдары, жобалар және ойындар жасау.",
                "level": "beginner",
                "language": "kk",
                "modality": "group",
                "price": 25000,
                "duration_weeks": 16,
                "age_from": 11,
                "image_url": "https://images.unsplash.com/photo-1526379095098-d400fd0bf935?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80"
            },
            {
                "title": "Web-дамыту",
                "description": "HTML, CSS, JavaScript және адаптивті верстка. Нөлден бірінші веб-сайтқа дейін. React және современные фреймворктер.",
                "level": "beginner",
                "language": "kk",
                "modality": "group",
                "price": 30000,
                "duration_weeks": 20,
                "age_from": 12,
                "image_url": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80"
            },
            {
                "title": "Roblox",
                "description": "Roblox Studio-да әлемдер мен геймплей жасау, Lua тілінде скрипттер жазу, ойынды жариялау және монетизация.",
                "level": "beginner",
                "language": "kk",
                "modality": "group",
                "price": 22000,
                "duration_weeks": 14,
                "age_from": 10,
                "image_url": "https://images.unsplash.com/photo-1511512578047-dfb367046420?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80"
            },
            {
                "title": "Жасанды интеллект",
                "description": "ИИ технологияларын үйреніңіз: ChatGPT, промпт-инжиниринг, нейросетьтер, компьютерлік көру және практикалық жобалар.",
                "level": "intermediate",
                "language": "kk",
                "modality": "group",
                "price": 28000,
                "duration_weeks": 12,
                "age_from": 13,
                "image_url": "https://images.unsplash.com/photo-1677442136019-21780ecad995?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80"
            },
            {
                "title": "Компьютерлік сауаттылық",
                "description": "Компьютердің негіздері, Windows/Mac жұмыс, офис бағдарламалары (Word, Excel, PowerPoint), интернет қауіпсіздігі.",
                "level": "beginner",
                "language": "kk",
                "modality": "group",
                "price": 15000,
                "duration_weeks": 10,
                "age_from": 8,
                "image_url": "https://images.unsplash.com/photo-1516321318423-f06f85b504d1?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80"
            },
            {
                "title": "Java",
                "description": "Java бағдарламалау тілін үйреніңіз. ООП, алгоритмдер, Android дамыту, жобалар мен практика.",
                "level": "intermediate",
                "language": "kk",
                "modality": "group",
                "price": 32000,
                "duration_weeks": 18,
                "age_from": 14,
                "image_url": "https://images.unsplash.com/photo-1542831371-29b0f74f9713?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80"
            }
        ]
        
        added_count = 0
        for course_data in courses_data:
            # Проверяем, существует ли курс с таким названием
            existing_course = Course.query.filter_by(title=course_data["title"]).first()
            if existing_course:
                print(f"'{course_data['title']}' курсы қазірдің өзінде бар, өткізіп жіберілді.")
                continue
            
            course = Course(**course_data)
            db.session.add(course)
            added_count += 1
            print(f"✅ '{course_data['title']}' курсы қосылды")
        
        if added_count > 0:
            db.session.commit()
            print(f"\n🎉 Барлығы {added_count} курс қосылды!")
        else:
            print("\n⚠️ Жаңа курс қосылмады (барлығы қазірдің өзінде бар)")
        
        total = Course.query.count()
        print(f"📊 Барлығы базада {total} курс бар")

if __name__ == "__main__":
    add_courses()

