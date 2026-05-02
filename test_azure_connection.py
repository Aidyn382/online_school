#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Azure базасына қосылуды тестілеу скрипті
"""

import os
import sys
from app import app, db

def test_connection():
    database_url = os.environ.get('DATABASE_URL')
    
    if not database_url:
        print("❌ Қате: DATABASE_URL environment variable табылмады!")
        print()
        print("Қолдану:")
        print('  export DATABASE_URL="your_connection_string"')
        print("  python test_azure_connection.py")
        sys.exit(1)
    
    print("=" * 70)
    print("🔍 Azure базасына қосылуды тестілеу")
    print("=" * 70)
    print()
    print(f"📊 Connection String: {database_url[:50]}...")
    print()
    
    try:
        with app.app_context():
            # База деректеріне қосылуды тексеру
            db.engine.connect()
            print("✅ База деректеріне қосылу сәтті!")
            print()
            
            # Кестелерді тексеру
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            tables = inspector.get_table_names()
            
            print(f"📋 Табылған кестелер ({len(tables)}):")
            for table in tables:
                print(f"   - {table}")
            
            print()
            print("=" * 70)
            print("✅ Тестілеу сәтті аяқталды!")
            print("=" * 70)
            
    except Exception as e:
        print()
        print("=" * 70)
        print(f"❌ Қате: {str(e)}")
        print("=" * 70)
        print()
        print("Тексеріңіз:")
        print("1. Connection string дұрыс па?")
        print("2. Firewall ережелері дұрыс па?")
        print("3. Қажетті драйверлер орнатылған ба?")
        print("4. Username және password дұрыс па?")
        sys.exit(1)

if __name__ == '__main__':
    test_connection()
