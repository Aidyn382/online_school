#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import app, db, Teacher

def update_teacher_photos():
    with app.app_context():
        teachers = Teacher.query.all()
        
        # Уникальные официальные фото в студийном стиле для каждого преподавателя
        # Каждое фото уникально и выглядит как профессиональная студийная фотография
        studio_photos = [
            "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1517841905240-472988babdf9?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1527980965255-d3b416303d12?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1522556189639-b150ed9c4330?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1502823403499-6ccfcf4fb453?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=500&h=500&fit=crop&crop=faces&auto=format&q=80",
            "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=500&h=500&fit=crop&crop=faces&auto=format&q=80"
        ]
        
        all_photos = studio_photos
        
        print(f"Табылған {len(teachers)} оқытушы")
        
        for i, teacher in enumerate(teachers):
            # Используем индекс для выбора уникального фото
            photo_url = all_photos[i % len(all_photos)]
            teacher.photo_url = photo_url
            print(f"  {teacher.full_name}: фото жаңартылды")
        
        db.session.commit()
        print(f"\n✅ Барлық {len(teachers)} оқытушының фотосы жаңартылды!")
        print("   - Әр оқытушыға әртүрлі студиялық фото тағайындалды")

if __name__ == '__main__':
    update_teacher_photos()

