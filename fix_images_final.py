#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Финальное исправление изображений - добавляем правильные параметры
"""
from app import app, db, Course

def fix_images_final():
    with app.app_context():
        # Используем полные URL с параметрами для правильной загрузки
        course_images = {
            "Python": "https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=600&fit=crop&auto=format&q=80",
            "Web-дамыту": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&h=600&fit=crop&auto=format&q=80",
            "Roblox": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800&h=600&fit=crop&auto=format&q=80",
            "Жасанды интеллект": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=600&fit=crop&auto=format&q=80",
            "Компьютерлік сауаттылық": "https://images.unsplash.com/photo-1516321318423-f06f85b504d1?w=800&h=600&fit=crop&auto=format&q=80",
            "Java": "https://images.unsplash.com/photo-1542831371-29b0f74f9713?w=800&h=600&fit=crop&auto=format&q=80"
        }
        
        updated_count = 0
        for title, image_url in course_images.items():
            course = Course.query.filter_by(title=title).first()
            if course:
                course.image_url = image_url
                updated_count += 1
                print(f"✅ '{title}' - сурет жаңартылды")
            else:
                print(f"⚠️ '{title}' курсы табылмады")
        
        # Также обновим курс "web" если он есть
        web_course = Course.query.filter_by(title="web").first()
        if web_course:
            web_course.image_url = "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&h=600&fit=crop&auto=format&q=80"
            print("✅ 'web' курсының суреті жаңартылды")
        
        if updated_count > 0:
            db.session.commit()
            print(f"\n🎉 Барлығы {updated_count} курс суреті жаңартылды!")
        else:
            print("\n⚠️ Ешқандай сурет жаңартылмады")

if __name__ == "__main__":
    fix_images_final()

