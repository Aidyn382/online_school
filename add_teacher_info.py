#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Добавление информации о преподавателях: опыт работы, образование, место работы
"""
from app import app, db, Teacher

def add_teacher_info():
    with app.app_context():
        # Информация для каждого преподавателя
        teachers_info = {
            "Айгүл Нұрланқызы": {
                "workplace": "Kaspi.kz - Senior Frontend Developer",
                "education": "Қазақ Ұлттық Университеті, Факультет информатика және басқару, Computer Science",
                "experience": "7 жыл веб-дамыту саласында. React, Vue.js, Angular бойынша тәжірибелі маман."
            },
            "Ерлан Қасымов": {
                "workplace": "Halyk Bank - Tech Lead",
                "education": "Қазақ-Британ Техникалық Университеті, Информатика мамандығы",
                "experience": "10 жыл бағдарламалау саласында. Backend дамыту, микросервис архитектурасы бойынша маман."
            },
            "Алма Нұртазина": {
                "workplace": "Jusan Bank - Full Stack Developer",
                "education": "Satbayev University, Информатика және басқару жүйелері",
                "experience": "6 жыл Python, Django, Flask бойынша тәжірибе. Веб-қосымшалар әзірлеу маманы."
            },
            "Дәулет Серікбаев": {
                "workplace": "Freedom Finance - Senior Backend Developer",
                "education": "Қазақ Ұлттық Техникалық Зерттеу Университеті, Информатика",
                "experience": "8 жыл Java, Spring Framework бойынша тәжірибе. Enterprise қосымшалар әзірлеу маманы."
            },
            "Гүлнұр Ахметова": {
                "workplace": "Kolesa Group - Frontend Team Lead",
                "education": "Қазақ Ұлттық Университеті, Математика және механика факультеті",
                "experience": "9 жыл Frontend дамыту саласында. React, TypeScript, Next.js бойынша тәжірибелі маман."
            },
            "Бауыржан Төлеуов": {
                "workplace": "Chocofamily - Full Stack Developer",
                "education": "Қазақ-Британ Техникалық Университеті, Computer Science",
                "experience": "7 жыл веб-дамыту саласында. Node.js, Express, MongoDB бойынша маман."
            },
            "Жанар Құдайбергенова": {
                "workplace": "Kaspi.kz - Data Engineer",
                "education": "Қазақ Ұлттық Университеті, Математика және механика факультеті, Прикладная математика",
                "experience": "6 жыл Data Science және машиндық оқыту саласында. Python, TensorFlow, PyTorch бойынша тәжірибе."
            },
            "Нұрлан Байжанов": {
                "workplace": "Halyk Bank - DevOps Engineer",
                "education": "Satbayev University, Информатика және басқару жүйелері",
                "experience": "8 жыл DevOps және Cloud Infrastructure саласында. AWS, Docker, Kubernetes бойынша маман."
            },
            "Айжан Сағынтаева": {
                "workplace": "Jusan Bank - Mobile Developer",
                "education": "Қазақ Ұлттық Университеті, Факультет информатика және басқару",
                "experience": "5 жыл мобильді дамыту саласында. React Native, Flutter бойынша тәжірибелі маман."
            },
            "Марат Жұмабеков": {
                "workplace": "Kaspi.kz - Backend Developer",
                "education": "Қазақ Ұлттық Техникалық Зерттеу Университеті, Информатика",
                "experience": "7 жыл Python, Django, FastAPI бойынша тәжірибе. REST API және микросервис архитектурасы маманы."
            },
            "Сауле Әбілқасымова": {
                "workplace": "Halyk Bank - Frontend Developer",
                "education": "Қазақ-Британ Техникалық Университеті, Computer Science",
                "experience": "6 жыл Frontend дамыту саласында. Vue.js, Nuxt.js, TypeScript бойынша маман."
            },
            "Ерболат Нұрғалиев": {
                "workplace": "Chocofamily - Senior Backend Developer",
                "education": "Satbayev University, Информатика және басқару жүйелері",
                "experience": "9 жыл Java, Spring Boot, Microservices бойынша тәжірибе. Enterprise қосымшалар әзірлеу маманы."
            },
            "Данияр Құдайбергенов": {
                "workplace": "Kaspi.kz - Full Stack Developer",
                "education": "Қазақ Ұлттық Университеті, Факультет информатика және басқару",
                "experience": "7 жыл веб-дамыту саласында. React, Node.js, PostgreSQL бойынша тәжірибелі маман."
            },
            "Алтынай Жұмабекова": {
                "workplace": "Jusan Bank - Frontend Developer",
                "education": "Қазақ Ұлттық Университеті, Математика және механика факультеті",
                "experience": "5 жыл Frontend дамыту саласында. Angular, RxJS, TypeScript бойынша маман."
            },
            "Талғат Сейтқазиев": {
                "workplace": "Halyk Bank - Backend Developer",
                "education": "Қазақ Ұлттық Техникалық Зерттеу Университеті, Информатика",
                "experience": "8 жыл .NET, C#, ASP.NET Core бойынша тәжірибе. Enterprise қосымшалар әзірлеу маманы."
            },
            "Жұлдыз Нұрғалиева": {
                "workplace": "Kaspi.kz - QA Engineer",
                "education": "Қазақ Ұлттық Университеті, Факультет информатика және басқару",
                "experience": "6 жыл тестілеу саласында. Автоматизацияланған тестілеу, Selenium, Cypress бойынша маман."
            },
            "Асылбек Мұхамеджанов": {
                "workplace": "Chocofamily - Mobile Developer",
                "education": "Satbayev University, Информатика және басқару жүйелері",
                "experience": "7 жыл мобильді дамыту саласында. Android, Kotlin, Java бойынша тәжірибелі маман."
            },
            "Айжан Нұртазина": {
                "workplace": "Jusan Bank - Python Developer",
                "education": "Қазақ Ұлттық Университеті, Факультет информатика және басқару",
                "experience": "6 жыл Python, Flask, Django бойынша тәжірибе. Веб-қосымшалар және API әзірлеу маманы."
            },
            "Нұрбек Төлеуов": {
                "workplace": "Kaspi.kz - Frontend Developer",
                "education": "Қазақ-Британ Техникалық Университеті, Computer Science",
                "experience": "6 жыл Frontend дамыту саласында. React, TypeScript, Next.js бойынша маман."
            }
        }
        
        updated_count = 0
        for name, info in teachers_info.items():
            teacher = Teacher.query.filter_by(full_name=name).first()
            if teacher:
                teacher.workplace = info["workplace"]
                teacher.education = info["education"]
                teacher.experience = info["experience"]
                updated_count += 1
                print(f"✅ '{name}' - ақпарат қосылды")
            else:
                print(f"⚠️ '{name}' оқытушы табылмады")
        
        if updated_count > 0:
            db.session.commit()
            print(f"\n🎉 {updated_count} оқытушыға ақпарат қосылды!")
        else:
            print("\n⚠️ Ешқандай ақпарат қосылмады")
        
        # Проверяем всех преподавателей
        all_teachers = Teacher.query.all()
        print(f"\n📊 Барлығы {len(all_teachers)} оқытушы")
        for t in all_teachers:
            has_info = bool(t.workplace or t.education or t.experience)
            print(f"  - {t.full_name}: {'✅' if has_info else '❌'}")

if __name__ == "__main__":
    add_teacher_info()

