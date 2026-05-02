#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db, Course

def update_courses_prices_and_duration():
    with app.app_context():
        courses = Course.query.filter_by(is_deleted=False).all()
        
        # Разные длительности для курсов (в месяцах)
        durations = [2, 3, 4, 5, 6, 3]
        
        print(f"Табылған {len(courses)} курс")
        
        for i, course in enumerate(courses):
            # Увеличиваем цену, добавляя нули (умножаем на 10)
            if course.price:
                old_price = course.price
                course.price = int(course.price * 10)
                print(f"  {course.title}: бағасы {old_price}₸ → {course.price}₸")
            
            # Устанавливаем разную длительность
            duration = durations[i % len(durations)]
            course.duration_months = duration
            print(f"  {course.title}: ұзақтығы → {duration} ай")
        
        db.session.commit()
        print(f"\n✅ Барлық {len(courses)} курс жаңартылды!")
        print("   - Бағаларға нөл қосылды (×10)")
        print("   - Ұзақтықтар әртүрлі болды (2-6 ай)")

if __name__ == '__main__':
    update_courses_prices_and_duration()

