import socket  # ייבוא הספרייה המובנית לניהול רשתות ותקשורת
import json    # ייבוא הספרייה לטיפול במבנה נתונים JSON


class ClientBridge:  # הגדרת מחלקה לניהול התקשורת מול השרת
    def __init__(self, host='127.0.0.1', port=12345):  # בנאי (Constructor) שמאתחל את פרטי השרת
        self.host = host  # שמירת כתובת השרת כמאפיין של האובייקט
        self.port = port  # שמירת הפורט כמאפיין של האובייקט

    def send_data(self, action_type, data_dict):  # מתודה לשליחת נתונים וקבלת תשובה מהשרת
        try:
            # שימוש ב-with מבטיח שהסוקט ייסגר אוטומטית בסיום, גם אם הייתה שגיאה
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
                client_socket.connect((self.host, self.port))  # התחברות לכתובת ולפורט השמורים במחלקה

                # הכנת חבילת ה-JSON
                payload = {
                    'action': action_type,
                    'data': data_dict
                } #יצירת מילון פייתון חדש ומאורגן בשם payload

                # קידוד ושליחת הנתונים4.
                client_socket.sendall(json.dumps(payload).encode('utf-8')) #הפיכת מילון למחרוזת בפורמט JSON, הפיכת מחרוזת למערך ביטים בקידוד בינלאומי, שליחת מערך הביטים אל השרת באמצעות TCP


                # 5. קבלת התשובה והאימות מהשרת דרך הסוקט
                server_response = client_socket.recv(4096)  # הלקוח מחכה לתשובה חוזרת מהשרת
                response_json = json.loads(server_response.decode('utf-8'))  # פעולה הפוכה

                return response_json #החזרת אובייקט תשובה, על מנת שהדף ידע להעביר עמוד או להעלות הודעה

        except Exception as e:
            return {'success': False, 'message': f'Socket error: {e}'}
