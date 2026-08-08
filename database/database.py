import mariadb
import json


class Database:

    def __init__(self):

        self.connection = None
        self.cursor = None

    def connect(self):

        try:

            self.connection = mariadb.connect(

                host="localhost",

                user="ai_user",

                password="ai_password",

                database="ai_vision"

            )

            self.cursor = self.connection.cursor()

            print("[DATABASE] Connected")

            return True

        except Exception as e:

            print("[DATABASE]", e)

            return False


    def disconnect(self):

        if self.connection:

            self.connection.close()

            print("[DATABASE] Disconnected")


    def save_event(self, event):

        sql = """

        INSERT INTO events

        (event_time,event_type,details,ai_description)

        VALUES

        (%s,%s,%s,%s)

        """

        details = json.dumps(event.get("details", {}))

        ai = ""

        if "ai" in event:

            ai = json.dumps(event["ai"])

        self.cursor.execute(

            sql,

            (

                event["time"],

                event["type"],

                details,

                ai

            )

        )

        self.connection.commit()

        print("[DATABASE] Event Saved")


    def on_event(self, event):

        self.save_event(event)

    def latest(self):

        self.cursor.execute("""

            SELECT

            id,
            event_time,
            event_type,
            details,
            ai_description

            FROM events

            ORDER BY id DESC

            LIMIT 1

        """)

        row = self.cursor.fetchone()

        if row is None:

            return {}

        return {

            "id": row[0],

            "time": row[1],

            "type": row[2],

            "details": json.loads(row[3]),

            "ai": json.loads(row[4]) if row[4] else {}

        }