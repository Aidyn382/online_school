#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Уникальные изображения для каждого курса
"""
from app import app, db, Course

def fix_unique_images():
    with app.app_context():
        # Уникальные изображения для каждого курса
        course_images = {
            "Python": "https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=600&fit=crop&auto=format&q=80",
            "Web-дамыту": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&h=600&fit=crop&auto=format&q=80",
            "Roblox": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800&h=600&fit=crop&auto=format&q=80",
            "Жасанды интеллект": "https://images.unsplash.com/photo-1555255707-c07966088b7b?w=800&h=600&fit=crop&auto=format&q=80",
            "Компьютерлік сауаттылық": "https://images.unsplash.com/photo-1516321318423-f06f85b504d1?w=800&h=600&fit=crop&auto=format&q=80",
            "Java": "https://images.unsplash.com/photo-1542831371-29b0f74f9713?w=800&h=600&fit=crop&auto=format&q=80",
            "web": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=800&h=600&fit=crop&auto=format&q=80"
        }
        
        updated_count = 0
        for title, image_url in course_images.items():
            course = Course.query.filter_by(title=title).first()
            if course:
                old_url = course.image_url
                course.image_url = image_url
                if old_url != image_url:
                    updated_count += 1
                    print(f"✅ '{title}' - сурет ауыстырылды")
                else:
                    print(f"✓ '{title}' - сурет дұрыс")
            else:
                print(f"⚠️ '{title}' курсы табылмады")
        
        if updated_count > 0:
            db.session.commit()
            print(f"\n🎉 {updated_count} курс суреті жаңартылды!")
        else:
            print("\n✓ Барлық суреттер бірегей және дұрыс")

if __name__ == "__main__":
    fix_unique_images()

