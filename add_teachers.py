#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для добавления 20 преподавателей
"""
from app import app, db, Teacher

def add_teachers():
    with app.app_context():
        teachers_data = [
            {"full_name": "Айгүл Нұрланқызы", "specialty": "Python бағдарламалау", "phone": "+7 777 123 4567", "email": "aigul@onlineschool.kz", "bio": "5 жыл тәжірибесі бар Python әзірлеушісі. Алгоритмдер мен деректер құрылымдары бойынша маман."},
            {"full_name": "Ерлан Қасымов", "specialty": "Web-дамыту", "phone": "+7 777 234 5678", "email": "erlan@onlineschool.kz", "bio": "Full-stack әзірлеуші. React, Node.js, Django бойынша 7 жыл тәжірибесі бар."},
            {"full_name": "Алма Нұртазина", "specialty": "Roblox дамыту", "phone": "+7 777 345 6789", "email": "alma@onlineschool.kz", "bio": "Roblox Studio маманы. 50+ ойын жасаған, Lua скрипттер бойынша тәжірибелі оқытушы."},
            {"full_name": "Дәулет Серікбаев", "specialty": "Жасанды интеллект", "phone": "+7 777 456 7890", "email": "daulet@onlineschool.kz", "bio": "ИИ және машиндық оқыту саласындағы маман. ChatGPT, нейросетьтер бойынша тәжірибесі бар."},
            {"full_name": "Гүлнұр Ахметова", "specialty": "Компьютерлік сауаттылық", "phone": "+7 777 567 8901", "email": "gulnur@onlineschool.kz", "bio": "Бастапқы деңгейдегі балаларға компьютердің негіздерін үйретеді. 10+ жыл тәжірибесі."},
            {"full_name": "Бауыржан Төлеуов", "specialty": "Java бағдарламалау", "phone": "+7 777 678 9012", "email": "bauyrzhan@onlineschool.kz", "bio": "Java және Android дамыту маманы. Enterprise деңгейдегі жобаларда жұмыс істеген."},
            {"full_name": "Жанар Құдайбергенова", "specialty": "Python бағдарламалау", "phone": "+7 777 789 0123", "email": "zhanar@onlineschool.kz", "bio": "Python және Django маманы. Веб-қосымшалар мен API әзірлеу бойынша тәжірибелі."},
            {"full_name": "Нұрлан Байжанов", "specialty": "Web-дамыту", "phone": "+7 777 890 1234", "email": "nurlan@onlineschool.kz", "bio": "Frontend әзірлеушісі. HTML, CSS, JavaScript, Vue.js бойынша маман."},
            {"full_name": "Айжан Сағынтаева", "specialty": "Roblox дамыту", "phone": "+7 777 901 2345", "email": "aizhan@onlineschool.kz", "bio": "Roblox ойын дизайнері. 3D моделдеу және геймдизайн бойынша тәжірибелі оқытушы."},
            {"full_name": "Марат Жұмабеков", "specialty": "Жасанды интеллект", "phone": "+7 777 012 3456", "email": "marat@onlineschool.kz", "bio": "ИИ саласындағы зерттеуші. Компьютерлік көру және табиғи тілді өңдеу бойынша маман."},
            {"full_name": "Сауле Әбілқасымова", "specialty": "Компьютерлік сауаттылық", "phone": "+7 777 123 4568", "email": "saule@onlineschool.kz", "bio": "Балаларға компьютердің негіздерін үйрету маманы. Офис бағдарламалары бойынша тәжірибелі."},
            {"full_name": "Ерболат Нұрғалиев", "specialty": "Java бағдарламалау", "phone": "+7 777 234 5679", "email": "erbolat@onlineschool.kz", "bio": "Java және Spring Framework маманы. Backend әзірлеу бойынша 8 жыл тәжірибесі бар."},
            {"full_name": "Айнур Тасболатова", "specialty": "Python бағдарламалау", "phone": "+7 777 345 6790", "email": "ainur@onlineschool.kz", "bio": "Python және Data Science маманы. Машиндық оқыту және деректерді талдау бойынша тәжірибелі."},
            {"full_name": "Данияр Құдайбергенов", "specialty": "Web-дамыту", "phone": "+7 777 456 7901", "email": "daniyar@onlineschool.kz", "bio": "Full-stack әзірлеуші. React, Angular, Node.js бойынша маман."},
            {"full_name": "Алтынай Жұмабекова", "specialty": "Roblox дамыту", "phone": "+7 777 567 9012", "email": "altynai@onlineschool.kz", "bio": "Roblox ойын әзірлеушісі. Lua скрипттер және ойын механикасы бойынша тәжірибелі."},
            {"full_name": "Талғат Сейтқазиев", "specialty": "Жасанды интеллект", "phone": "+7 777 678 0123", "email": "talgat@onlineschool.kz", "bio": "ИИ және Deep Learning маманы. Нейросетьтер жобалау бойынша тәжірибелі."},
            {"full_name": "Жұлдыз Нұрғалиева", "specialty": "Компьютерлік сауаттылық", "phone": "+7 777 789 1234", "email": "zhuldyz@onlineschool.kz", "bio": "Бастапқы деңгейдегі оқушыларға компьютерді үйрету маманы."},
            {"full_name": "Асылбек Мұхамеджанов", "specialty": "Java бағдарламалау", "phone": "+7 777 890 2345", "email": "asylbek@onlineschool.kz", "bio": "Java және Android дамыту маманы. Мобильді қосымшалар әзірлеу бойынша тәжірибелі."},
            {"full_name": "Айжан Нұртазина", "specialty": "Python бағдарламалау", "phone": "+7 777 901 3456", "email": "aizhan2@onlineschool.kz", "bio": "Python және Flask маманы. Веб-қосымшалар әзірлеу бойынша тәжірибелі оқытушы."},
            {"full_name": "Нұрбек Төлеуов", "specialty": "Web-дамыту", "phone": "+7 777 012 4567", "email": "nurbek@onlineschool.kz", "bio": "Frontend әзірлеушісі. React, TypeScript, Next.js бойынша маман."}
        ]
        
        added_count = 0
        for teacher_data in teachers_data:
            # Проверяем, существует ли преподаватель
            existing = Teacher.query.filter_by(email=teacher_data["email"]).first()
            if existing:
                print(f"⚠️ '{teacher_data['full_name']}' қазірдің өзінде бар, өткізіп жіберілді.")
                continue
            
            teacher = Teacher(**teacher_data)
            teacher.set_password('teacher123')  # Пароль для входа
            db.session.add(teacher)
            added_count += 1
            print(f"✅ '{teacher_data['full_name']}' - {teacher_data['specialty']}")
        
        if added_count > 0:
            db.session.commit()
            print(f"\n🎉 Барлығы {added_count} оқытушы қосылды!")
        else:
            print("\n⚠️ Жаңа оқытушы қосылмады (барлығы қазірдің өзінде бар)")
        
        total = Teacher.query.count()
        print(f"📊 Барлығы базада {total} оқытушы бар")

if __name__ == "__main__":
    add_teachers()

