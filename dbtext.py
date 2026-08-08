from database.database import Database

db = Database()

if db.connect():

    event = {

        "time": "2026-08-08 21:00:00",

        "type": "TEST_EVENT",

        "details": {

            "message": "Database Test"

        },

        "ai": {

            "description": "This is a test."

        }

    }

    db.save_event(event)

    db.disconnect()