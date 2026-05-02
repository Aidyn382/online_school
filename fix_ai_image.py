#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Исправление изображения для курса Жасанды интеллект
"""
from app import app, db, Course

def fix_ai_image():
    with app.app_context():
        # Используем несколько вариантов надежных URL для ИИ
        ai_urls = [
            "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=600&fit=crop&auto=format&q=80",
            "https://images.unsplash.com/photo-1555255707-c07966088b7b?w=800&h=600&fit=crop&auto=format&q=80",
            "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?w=800&h=600&fit=crop&auto=format&q=80"
        ]
        
        course = Course.query.filter_by(title="Жасанды интеллект").first()
        if course:
            # Используем первый URL, если не работает - можно попробовать другие
            course.image_url = ai_urls[0]
            db.session.commit()
            print(f"✅ 'Жасанды интеллект' курсының суреті жаңартылды")
            print(f"URL: {ai_urls[0]}")
            print(f"\nЕгер сурет әлі көрінбесе, мына URL-лерді пайдаланыңыз:")
            for i, url in enumerate(ai_urls[1:], 1):
                print(f"   Вариант {i+1}: {url}")
        else:
            print("⚠️ 'Жасанды интеллект' курсы табылмады")

if __name__ == "__main__":
    fix_ai_image()

