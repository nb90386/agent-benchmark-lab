#!/usr/bin/env python3
"""Seed demo data"""
import sys
sys.path.insert(0, '.')
from lib.database import seed_demo_data, init_db

init_db()
seed_demo_data()
print("Demo data seeded successfully")
