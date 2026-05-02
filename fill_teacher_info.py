#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db, Teacher, Course

def fill_teacher_info():
    with app.app_context():
        teachers = Teacher.query.all()
        courses = Course.query.filter_by(is_deleted=False).all()
        
        # Места работы для преподавателей
        workplaces = [
            "Kaspi.kz - Frontend Developer",
            "Halyk Bank - Backend Developer",
            "Kazakhtelecom - Full-stack Developer",
            "Google Kazakhstan - Software Engineer",
            "Microsoft Kazakhstan - Developer",
            "EPAM Systems - Senior Developer",
            "TechOrda - Lead Developer",
            "Astana IT University - Преподаватель",
            "KazNU - Преподаватель",
            "KBTU - Преподаватель",
            "Jusan Bank - Tech Lead",
            "ForteBank - Developer",
            "Beeline Kazakhstan - Software Engineer",
            "Tele2 Kazakhstan - Developer",
            "One Technologies - Senior Developer",
            "Arbuz.kz - Full-stack Developer",
            "Chocofamily - Tech Lead",
            "Kolesa Group - Developer",
            "iitu - Преподаватель",
            "Freelance - Senior Developer"
        ]
        
        # Образование для преподавателей
        educations = [
            "Қазақ-Британ Техникалық Университеті, Computer Science",
            "Қазақ Ұлттық Университеті, Информатика",
            "Еуразия Ұлттық Университеті, Математика және Информатика",
            "Алматы Технологиялық Университеті, Ақпараттық жүйелер",
            "Satbayev University, Computer Engineering",
            "IITU, Software Engineering",
            "KBTU, Information Systems",
            "KazNU, Applied Mathematics",
            "ENU, Computer Science",
            "AITU, Information Technology",
            "KBTU, Computer Science",
            "KazNU, Информатика",
            "IITU, Software Engineering",
            "KBTU, Information Technology",
            "AITU, Computer Science",
            "ENU, Applied Mathematics",
            "KazNU, Computer Engineering",
            "KBTU, Software Engineering",
            "IITU, Information Systems",
            "AITU, Computer Science"
        ]
        
        print(f"Табылған {len(teachers)} оқытушы")
        
        for i, teacher in enumerate(teachers):
            # Заполняем место работы
            if not teacher.workplace or teacher.workplace.strip() == '':
                teacher.workplace = workplaces[i % len(workplaces)]
                print(f"  {teacher.full_name}: жұмыс орны қосылды - {teacher.workplace}")
            
            # Заполняем образование
            if not teacher.education or teacher.education.strip() == '':
                teacher.education = educations[i % len(educations)]
                print(f"  {teacher.full_name}: білімі қосылды")
            
            # Убеждаемся, что есть опыт работы
            if not teacher.experience or teacher.experience.strip() == '':
                import random
                years = random.randint(2, 10)
                teacher.experience = f"{years} жыл"
                print(f"  {teacher.full_name}: тәжірибесі қосылды - {teacher.experience}")
        
        db.session.commit()
        print(f"\n✅ Барлық {len(teachers)} оқытушының ақпараты толықтырылды!")
        print("   - Жұмыс орны қосылды")
        print("   - Білімі қосылды")
        print("   - Тәжірибесі қосылды")

if __name__ == '__main__':
    fill_teacher_info()

