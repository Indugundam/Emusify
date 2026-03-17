#!/usr/bin/env python3
"""Cleanup script for EmotionHistory table.

Deletes EmotionHistory rows older than RETENTION days (configurable).

Usage:
  python scripts/cleanup_db.py [--days N]

By default reads `EMOTION_RETENTION_DAYS` from the Flask app config.
"""
import sys
import os
from datetime import datetime, timedelta

# Adjust path so we can import the app package
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, ROOT)

from app import app, db, EmotionHistory


def cleanup(retention_days: int):
    cutoff = datetime.utcnow().date() - timedelta(days=retention_days)
    with app.app_context():
        q = EmotionHistory.__table__
        deleted = EmotionHistory.query.filter(EmotionHistory.date < cutoff).delete(synchronize_session=False)
        db.session.commit()
        print(f"Deleted {deleted} EmotionHistory rows older than {retention_days} days (before {cutoff})")


if __name__ == '__main__':
    # default from config
    default_days = app.config.get('EMOTION_RETENTION_DAYS', 90)
    days = default_days
    if len(sys.argv) > 1:
        try:
            days = int(sys.argv[1])
        except ValueError:
            print('Invalid days argument, using config/default')

    cleanup(days)
