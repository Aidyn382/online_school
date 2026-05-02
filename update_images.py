#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для обновления изображений курсов
"""
from app import app, db, Course

def update_course_images():
    with app.app_context():
        # Обновляем изображения для всех курсов на более надежные URL
        course_images = {
            "Python": "https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=600&fit=crop",
            "Web-дамыту": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&h=600&fit=crop",
            "Roblox": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800&h=600&fit=crop",
            "Жасанды интеллект": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=600&fit=crop",
            "Компьютерлік сауаттылық": "https://images.unsplash.com/photo-1516321318423-f06f85b504d1?w=800&h=600&fit=crop",
            "Java": "https://images.unsplash.com/photo-1542831371-29b0f74f9713?w=800&h=600&fit=crop"
        }
        
        updated_count = 0
        for title, image_url in course_images.items():
            course = Course.query.filter_by(title=title).first()
            if course:
                course.image_url = image_url
                updated_count += 1
                print(f"✅ '{title}' курсының суреті жаңартылды")
            else:
                print(f"⚠️ '{title}' курсы табылмады")
        
        if updated_count > 0:
            db.session.commit()
            print(f"\n🎉 Барлығы {updated_count} курс суреті жаңартылды!")
        else:
            print("\n⚠️ Ешқандай сурет жаңартылмады")

if __name__ == "__main__":
    update_course_images()

